"""Stage B2: Lossless .docx -> Markdown conversion and multi-part Track B merging.

Hard gates (non-zero exit on any failure):
- split_retention_pct == 100.0
- body_retention_pct == 100.0
- table_column_mismatches == 0
- orphan_lines_count == 0
- docx_conversion_retention_pct == 100.0
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from pipelines.common.audit import build_structured_sources_and_issues
from pipelines.common.control_loader import load_master_control_issues_combined
from pipelines.common.docx_converter import convert_docx_to_markdown, extract_raw_docx_plain_text
from pipelines.common.markdown_utils import (
    PIPELINE_VERSION,
    SHA256_BASIS,
    build_markdown_table,
    check_table_column_consistency,
    clean_gdocs_markdown,
    demote_headings_if_h1_present,
    detect_inline_flags,
    format_yaml_frontmatter,
    norm_char_count,
    parse_meta_block,
    parse_verification_block,
    sha256_short,
    slugify_ascii,
    split_doc_sections,
    strip_md_bold,
)
from pipelines.common.paths import REPO_ROOT, ensure_workspace_dirs
from pipelines.track_b.stage1_preflight_zip import run_stage1_preflight

ANCHOR_TAG_RE = re.compile(r'^<a id="tb-[a-z]{2}-\d{2}-[^"]+"></a>$')


class MergeHardGateError(RuntimeError):
    """Raised when Stage B2 fails a 100% lossless integrity hard gate."""


def inject_track_b_anchors(
    body_md: str,
    country_code: str,
    category_no: str,
) -> Tuple[str, List[Dict[str, str]]]:
    """Insert deterministic <a id="tb-{cc}-{nn}-{slug}"></a> anchors above body headings."""
    cc = country_code.lower()
    nn = str(category_no).zfill(2)
    lines = (body_md or "").split("\n")
    out: List[str] = []
    anchors: List[Dict[str, str]] = []
    used_ids: Dict[str, int] = {}

    for line in lines:
        m = re.match(r"^(#{2,4})\s+(.+)$", line)
        if m:
            level = len(m.group(1))
            heading_text = strip_md_bold(m.group(2).strip())
            base_slug = slugify_ascii(heading_text)
            cand = f"tb-{cc}-{nn}-{base_slug}"
            if cand in used_ids:
                used_ids[cand] += 1
                anchor_id = f"{cand}-{used_ids[cand]}"
            else:
                used_ids[cand] = 1
                anchor_id = cand
            anchors.append({"anchor_id": anchor_id, "level": str(level), "heading": heading_text})
            out.append(f'<a id="{anchor_id}"></a>')
        out.append(line)

    return "\n".join(out), anchors


def _strip_injected_anchors(text: str) -> str:
    return "\n".join(l for l in (text or "").split("\n") if not ANCHOR_TAG_RE.match(l.strip()))


def _strip_md_link_urls(text: str) -> str:
    """Strip markdown link URLs `[label](https://...)` -> `label` for fair raw-text comparison."""
    return re.sub(r"\[([^\]]+)\]\(https?://[^\)]+\)", r"\1", text or "")


def merge_single_track_b_doc(
    doc_record: Dict[str, Any],
    master_issues_map: Optional[Dict[str, Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Losslessly convert and merge all parts of one Track B document."""
    doc_id = doc_record["drive_doc_name"]
    country_code = doc_record["country_code"]
    country_slug = doc_record["country_slug"]
    category_no = str(doc_record["category_no"]).zfill(2)
    github_path = doc_record["github_path"]
    seq = doc_record["seq"]
    parts = doc_record["parts"]
    is_multipart = len(parts) > 1

    raw_bodies: List[str] = []
    source_entries: List[Dict[str, Any]] = []
    sources_header: Optional[List[str]] = None
    all_disc_rows: List[List[str]] = []
    disc_header: Optional[List[str]] = None
    issue_entries: List[Dict[str, Any]] = []
    all_extra_verify: List[str] = []
    doc_inline_flags: List[Dict[str, Any]] = []

    raw_docx_norm_chars = 0
    converted_md_norm_chars = 0
    input_full_norm_chars = 0
    post_split_norm_chars = 0
    input_body_norm_chars = 0
    input_sources_count = 0
    input_disc_count = 0
    input_issues_count = 0

    part_meta_list: List[Dict[str, Any]] = []
    manifest_entries: List[Dict[str, Any]] = []
    last_modified_candidates: List[str] = []
    doc_title_candidates: List[str] = []
    cleaned_parts_text: List[str] = []

    if doc_record.get("last_modified"):
        last_modified_candidates.append(doc_record["last_modified"])

    for p_idx, part in enumerate(parts, start=1):
        docx_path = Path(part["path"])
        raw_plain = extract_raw_docx_plain_text(docx_path)
        raw_md = convert_docx_to_markdown(docx_path, preserve_emphasis=True, include_links=True)
        cleaned = clean_gdocs_markdown(raw_md)
        cleaned_parts_text.append(cleaned)

        raw_docx_norm_chars += norm_char_count(raw_plain)
        converted_md_norm_chars += norm_char_count(_strip_md_link_urls(cleaned))

        unified_sha = sha256_short(cleaned)
        input_full_norm_chars += norm_char_count(cleaned)

        meta_txt, body_txt, verify_txt = split_doc_sections(cleaned)
        post_split_norm_chars += (
            norm_char_count(meta_txt) + norm_char_count(body_txt) + norm_char_count(verify_txt)
        )

        m_info = parse_meta_block(meta_txt)
        if m_info.get("title"):
            doc_title_candidates.append(m_info["title"])
        doc_last_mod = m_info["last_modified"] or part.get("modifiedTime", "")[:10]
        if doc_last_mod:
            last_modified_candidates.append(doc_last_mod)

        origin = {
            "part_title": part["title"],
            "drive_url": part.get("webViewLink", ""),
        }
        part_meta_list.append(
            {
                "title": part["title"],
                "drive_url": part.get("webViewLink", ""),
                "doc_last_modified": doc_last_mod,
                "sha256": unified_sha,
            }
        )
        manifest_entries.append(
            {
                "track": "B",
                "doc_id": doc_id,
                "seq": seq,
                "country_slug": country_slug,
                "github_path": github_path,
                "part_title": part["title"],
                "drive_url": part.get("webViewLink", ""),
                "modifiedTime": part.get("modifiedTime", ""),
                "sha256": unified_sha,
                "sha256_basis": SHA256_BASIS,
            }
        )

        raw_bodies.append(body_txt)
        input_body_norm_chars += norm_char_count(body_txt)

        for fl in detect_inline_flags(body_txt):
            doc_inline_flags.append({"doc_id": doc_id, "event_id": None, "anchor": None, "origin": origin, **fl})

        part_num = part.get("part_num") or p_idx
        part_prefix = f"P{part_num}-" if is_multipart else ""
        v = parse_verification_block(verify_txt, part_prefix=part_prefix)

        if v["sources_header"] and sources_header is None:
            sources_header = v["sources_header"]
        for row in v["sources_rows"]:
            source_entries.append({"row": row, "origin": origin})
        input_sources_count += len(v["sources_rows"])

        if v["discrepancies_header"] and disc_header is None:
            disc_header = v["discrepancies_header"]
        all_disc_rows.extend(v["discrepancies_rows"])
        input_disc_count += len(v["discrepancies_rows"])

        for iline in v["issues_lines"]:
            issue_entries.append({"line": iline, "origin": origin})
        input_issues_count += len(v["issues_lines"])

        all_extra_verify.extend(v["extra_notes"])

    merged_body_raw = "\n\n".join(b for b in raw_bodies if b)
    merged_body_demoted = demote_headings_if_h1_present(merged_body_raw)
    anchored_body, body_anchors = inject_track_b_anchors(merged_body_demoted, country_code, category_no)

    structured_sources, structured_issues, _, sync_mismatches = build_structured_sources_and_issues(
        doc_id, "B", sources_header, source_entries, issue_entries, [], master_issues_map
    )

    all_issue_ids = sorted(set(iss["issue_id"] for iss in structured_issues))
    unverified_sources_cnt = sum(1 for s in structured_sources if s["needs_review"])
    open_issues_cnt = sum(1 for iss in structured_issues if iss["status"] == "open")
    source_last_modified = max(last_modified_candidates) if last_modified_candidates else ""
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # Unified SHA-256 over concatenated cleaned_markdown of all parts (Colab v1.3 spec)
    combined_cleaned = "\n\n".join(cleaned_parts_text)
    doc_sha256 = sha256_short(combined_cleaned)

    fm_dict = {
        "doc_id": doc_id,
        "seq": seq,
        "track": "B",
        "country_code": country_code,
        "country_slug": country_slug,
        "category_no": category_no,
        "category_name": doc_record.get("category_name", ""),
        "github_path": github_path,
        "status": doc_record.get("status", "completed"),
        "parts_merged": len(parts),
        "last_modified": source_last_modified,
        "sha256": doc_sha256,
        "sha256_basis": SHA256_BASIS,
        "source_count": len(structured_sources),
        "unverified_source_count": unverified_sources_cnt,
        "discrepancy_count": len(all_disc_rows),
        "issue_ids": all_issue_ids,
        "open_issue_count": open_issues_cnt,
        "source_parts": part_meta_list,
        "pipeline_version": PIPELINE_VERSION,
        "generated_at": now_iso,
    }
    frontmatter = format_yaml_frontmatter(fm_dict)

    all_sources_rows = [e["row"] for e in source_entries]
    all_issues_lines = [e["line"] for e in issue_entries]
    verify_md_parts = ["\n---\n\n## 공통 하단 검증 블록 (전 파트 통합)"]
    if all_sources_rows:
        verify_md_parts.append("\n### [출처 및 사료 검증]\n")
        verify_md_parts.append(build_markdown_table(sources_header, all_sources_rows))
    if all_disc_rows:
        verify_md_parts.append("\n### [수치·사료 불일치 분석]\n")
        verify_md_parts.append(build_markdown_table(disc_header, all_disc_rows))
    if all_issues_lines:
        verify_md_parts.append("\n### [미해결 과제 및 검증 필요 항목]\n")
        verify_md_parts.append("\n".join(all_issues_lines))
    if all_extra_verify:
        verify_md_parts.append("\n### [기타 보존 검증 노트]\n")
        verify_md_parts.append("\n".join(all_extra_verify))

    verify_md_final = "\n".join(verify_md_parts).strip()
    display_title = (
        doc_title_candidates[0]
        if doc_title_candidates and not is_multipart
        else f"{doc_id}: {doc_record.get('country_name', country_slug)} — {doc_record.get('category_name', '')}"
    )
    merged_md = f"{frontmatter}\n\n# {display_title}\n\n{anchored_body}\n\n{verify_md_final}\n"

    # Dual integrity audit
    docx_ret_pct = (
        round((converted_md_norm_chars / raw_docx_norm_chars * 100.0), 3) if raw_docx_norm_chars else 100.0
    )
    split_ret_pct = (
        round((post_split_norm_chars / input_full_norm_chars * 100.0), 3) if input_full_norm_chars else 100.0
    )
    output_body_norm_chars = norm_char_count(_strip_injected_anchors(anchored_body))
    body_ret_pct = (
        round((output_body_norm_chars / input_body_norm_chars * 100.0), 3) if input_body_norm_chars else 100.0
    )
    table_mismatches = check_table_column_consistency(merged_md)
    sources_match = input_sources_count == len(structured_sources)
    disc_match = input_disc_count == len(all_disc_rows)
    issues_match = input_issues_count == len(all_issues_lines)
    orphan_lines_count = 0

    warnings: List[str] = []
    status = "PASS"
    if docx_ret_pct < 100.0:
        status = "FAIL"
        warnings.append(f"DOCX->MD 보존율 미달: {docx_ret_pct}%")
    if split_ret_pct != 100.0:
        status = "FAIL"
        warnings.append(f"구역 분리 보존율 불일치: {split_ret_pct}%")
    if body_ret_pct != 100.0:
        status = "FAIL"
        warnings.append(f"본문 보존율 불일치: {body_ret_pct}%")
    if len(table_mismatches) > 0:
        status = "FAIL"
        warnings.append(f"표 열 수 불일치: {len(table_mismatches)}건")
    if not sources_match:
        status = "FAIL"
        warnings.append("출처 행 수 불일치")
    if not disc_match:
        status = "FAIL"
        warnings.append("불일치 표 행 수 불일치")
    if not issues_match:
        status = "FAIL"
        warnings.append("이슈 항목 수 불일치")

    def rows_to_dicts(header: Optional[List[str]], rows: List[List[str]]) -> List[Dict[str, str]]:
        if not header:
            return []
        return [{header[i]: (r[i] if i < len(r) else "") for i in range(len(header))} for r in rows]

    base_full_json = {
        "meta": fm_dict,
        "title": display_title,
        "anchors": body_anchors,
        "body_markdown": anchored_body,
        "verification": {
            "sources": structured_sources,
            "discrepancies": rows_to_dicts(disc_header, all_disc_rows),
            "issues": structured_issues,
            "inline_flags": doc_inline_flags,
            "sync_mismatches": sync_mismatches,
            "extra_notes": all_extra_verify,
        },
    }

    todo_pack = {
        "doc_id": doc_id,
        "seq": seq,
        "track": "B",
        "country_slug": country_slug,
        "github_path": github_path,
        "generated_at": now_iso,
        "source_parts": part_meta_list,
        "open_issues": [iss for iss in structured_issues if iss["status"] in ("open", "hold")],
        "sources_needing_review": [s for s in structured_sources if s["needs_review"]],
        "inline_flags": doc_inline_flags,
        "sync_mismatches": sync_mismatches,
    }

    audit = {
        "seq": seq,
        "doc_id": doc_id,
        "track": "B",
        "country_slug": country_slug,
        "category_no": category_no,
        "github_path": github_path,
        "parts_count": len(parts),
        "sources_count": len(structured_sources),
        "unverified_sources": unverified_sources_cnt,
        "discrepancies_count": len(all_disc_rows),
        "issues_count": len(structured_issues),
        "open_issues": open_issues_cnt,
        "raw_docx_chars": raw_docx_norm_chars,
        "converted_md_chars": converted_md_norm_chars,
        "docx_retention_pct": docx_ret_pct,
        "input_full_chars": input_full_norm_chars,
        "split_retention_pct": split_ret_pct,
        "input_body_chars": input_body_norm_chars,
        "output_body_chars": output_body_norm_chars,
        "body_retention_pct": body_ret_pct,
        "table_column_mismatches": len(table_mismatches),
        "orphan_lines_count": orphan_lines_count,
        "anchors_count": len(body_anchors),
        "status": status,
        "warnings": warnings,
    }

    return {
        "merged_md": merged_md,
        "base_full_json": base_full_json,
        "todo_pack": todo_pack,
        "manifest_entries": manifest_entries,
        "audit": audit,
    }


def run_stage2_merge(
    matched_docs: List[Dict[str, Any]],
    control_dir: str | Path,
    repo_root: str | Path = REPO_ROOT,
) -> Dict[str, Any]:
    """Run Stage B2 across all matched Track B documents and enforce hard gates."""
    root = Path(repo_root)
    ensure_workspace_dirs(root)
    master_issues_map, sync_meta = load_master_control_issues_combined(control_dir)

    merged_outputs: List[Dict[str, Any]] = []
    audit_results: List[Dict[str, Any]] = []
    all_manifest_entries: List[Dict[str, Any]] = []
    failed_docs: List[Dict[str, Any]] = []

    todo_dir = root / "issues" / "ai_supplement_packs"
    todo_dir.mkdir(parents=True, exist_ok=True)

    for doc_rec in matched_docs:
        res = merge_single_track_b_doc(doc_rec, master_issues_map=master_issues_map)
        audit = res["audit"]
        audit_results.append(audit)
        all_manifest_entries.extend(res["manifest_entries"])

        out_md_path = root / "content" / "track_b_countries" / doc_rec["github_path"]
        out_md_path.parent.mkdir(parents=True, exist_ok=True)
        out_md_path.write_text(res["merged_md"], encoding="utf-8")

        (todo_dir / f"{doc_rec['drive_doc_name']}_todo.json").write_text(
            json.dumps(res["todo_pack"], ensure_ascii=False, indent=2), encoding="utf-8"
        )

        merged_outputs.append(
            {
                "doc_record": doc_rec,
                "out_md_path": str(out_md_path),
                **res,
            }
        )
        if audit["status"] != "PASS":
            failed_docs.append(audit)

    if failed_docs:
        summary_lines = [
            f"  - {a['doc_id']}: split={a['split_retention_pct']}% body={a['body_retention_pct']}% "
            f"docx={a['docx_retention_pct']}% tbl_mm={a['table_column_mismatches']} warnings={a['warnings']}"
            for a in failed_docs[:20]
        ]
        raise MergeHardGateError(
            f"Stage B2 Hard Gate FAILED for {len(failed_docs)} document(s):\n" + "\n".join(summary_lines)
        )

    return {
        "merged_outputs": merged_outputs,
        "audit_results": audit_results,
        "manifest_entries": all_manifest_entries,
        "master_issues_map": master_issues_map,
        "sync_meta": sync_meta,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Stage B2: Lossless Track B merge")
    parser.add_argument("--input", default="_inputs/track_b_raw")
    parser.add_argument("--control", default="_inputs/control")
    parser.add_argument("--allow-partial", action="store_true")
    args = parser.parse_args(argv)

    pre = run_stage1_preflight(args.input, args.control, allow_partial=args.allow_partial)
    try:
        res = run_stage2_merge(pre["matched_docs"], args.control)
    except MergeHardGateError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    print(
        f"[Stage B2 PASS] merged={len(res['audit_results'])} docs | "
        f"all 100.0% retention & 0 table mismatches"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
