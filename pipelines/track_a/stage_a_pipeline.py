"""Track A pipeline (Stage 2 transition ready, Colab v1.3 spec).

Supports:
- Scanning 01_track_a_timeline/{00_prewar_background, 1936..1945, 99_postwar_settlement}
- Lossless .docx -> Markdown conversion and multi-part monthly merging
- Event-level parsing (period -> category -> event) with deterministic #evt-... anchors
- Generating content/track_a_timeline/, data/track_a/full_json/, data/track_a/ai_digest/
- Bidirectional Track A <-> Track B backlink extraction ([참조: CC_NN-slug]) -> dist_data/backlinks.json
- Combining with existing Track B outputs when invoked with --skip-track-b
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from pipelines.common.audit import build_global_reports, build_structured_sources_and_issues
from pipelines.common.control_loader import load_master_control_issues_combined
from pipelines.common.docx_converter import convert_docx_to_markdown
from pipelines.common.markdown_utils import (
    PIPELINE_VERSION,
    SHA256_BASIS,
    build_markdown_table,
    check_table_column_consistency,
    clean_gdocs_markdown,
    demote_headings_if_h1_present,
    expand_source_ids,
    format_yaml_frontmatter,
    group_parts,
    matches_filter,
    norm_char_count,
    parse_meta_block,
    parse_verification_block,
    sha256_short,
    split_doc_sections,
    strip_md_bold,
)
from pipelines.common.paths import COUNTRY_CODE_TO_SLUG, REPO_ROOT, ensure_workspace_dirs

TRACK_B_REF_RE = re.compile(r"\[참조:\s*([A-Z]{2})_(\d{2}-[a-z0-9\-]+)\]", re.IGNORECASE)


def slugify_event_anchor(base_id: str, date_str: str, idx: int) -> str:
    d = re.sub(r"[^0-9\-]", "", date_str or "")[:10]
    if not d:
        d = base_id
    return f"evt-{d}-{idx:02d}"


def extract_first_date(date_region_text: str) -> str:
    m = re.search(r"(\d{4}-\d{2}-\d{2})", date_region_text or "")
    return m.group(1) if m else ""


def parse_track_a_body(
    month_key: str,
    body_segments: List[Dict[str, Any]],
    anchor_style: str = "html_tag",
    normalize_headings: bool = True,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], str]:
    """Colab v1.3 Track A parser: period -> category -> event with deterministic anchors."""
    lines: List[str] = []
    line_origins: List[Dict[str, Any]] = []
    for seg_idx, seg in enumerate(body_segments):
        bt = seg["body_text"]
        if not bt:
            continue
        if seg_idx > 0 and lines:
            lines.append("")
            line_origins.append(seg["origin"])
        for ln in bt.split("\n"):
            lines.append(ln)
            line_origins.append(seg["origin"])

    periods: List[Dict[str, Any]] = []
    current_period: Optional[Dict[str, Any]] = None
    current_cat: Optional[Dict[str, Any]] = None
    current_event: Optional[Dict[str, Any]] = None
    orphan_lines: List[Dict[str, Any]] = []
    annotated_lines: List[str] = []

    field_re = re.compile(r"^\s*[-*]\s+\*\*([^*:]+?):?\*\*:?\s*(.*)$")
    plain_field_re = re.compile(
        r"^\s*[-*]\s+(날짜·지역|사건명|배경 및 원인|전개 및 수단|결과|관련 주체·지휘관|군사 사건 기재 요소|출처 식별)\s*:\s*(.*)$"
    )

    event_counter = 0
    event_start_line_map: Dict[int, Dict[str, Any]] = {}

    def finalize_event() -> None:
        nonlocal current_event
        if current_event is not None and current_cat is not None:
            current_cat["events"].append(current_event)
            current_event = None

    for idx, line in enumerate(lines):
        s = line.strip()
        if not s:
            continue

        if re.match(r"^#\s+", s) and not re.match(r"^##", s):
            finalize_event()
            header_clean = strip_md_bold(re.sub(r"^#\s+", "", s))
            dates = re.findall(r"\d{4}-\d{2}-\d{2}", header_clean)
            current_period = {
                "period_header": header_clean,
                "start_date": dates[0] if len(dates) >= 1 else "",
                "end_date": dates[1] if len(dates) >= 2 else (dates[0] if dates else ""),
                "categories": [],
            }
            periods.append(current_period)
            current_cat = None
            continue

        if re.match(r"^##\s+", s) and not re.match(r"^###", s):
            finalize_event()
            if current_period is None:
                current_period = {
                    "period_header": f"[{month_key}] 기본 구간",
                    "start_date": "",
                    "end_date": "",
                    "categories": [],
                }
                periods.append(current_period)
            cat_clean = strip_md_bold(re.sub(r"^##\s+", "", s))
            current_cat = {"category": cat_clean, "events": []}
            current_period["categories"].append(current_cat)
            continue

        fm = field_re.match(line) or plain_field_re.match(line)
        if fm:
            key = fm.group(1).strip().rstrip(":")
            val = fm.group(2).strip()
            if current_period is None:
                current_period = {
                    "period_header": f"[{month_key}] 미분류 구간",
                    "start_date": "",
                    "end_date": "",
                    "categories": [],
                }
                periods.append(current_period)
            if current_cat is None:
                current_cat = {"category": "미분류", "events": []}
                current_period["categories"].append(current_cat)

            if key in ("날짜·지역", "날짜", "일시·지역") or current_event is None:
                finalize_event()
                event_counter += 1
                start_d = extract_first_date(val)
                ev_id = f"EVT-{month_key}-{event_counter:03d}"
                anchor = slugify_event_anchor(month_key, start_d, event_counter)
                current_event = {
                    "event_id": ev_id,
                    "anchor": f"#{anchor}",
                    "anchor_id": anchor,
                    "start_date": start_d,
                    "category": current_cat["category"],
                    "date_region": val if ("날짜" in key or "일시" in key) else "",
                    "title": "",
                    "background": "",
                    "development": "",
                    "result": "",
                    "actors": "",
                    "military_details": "",
                    "sources": [],
                    "track_b_refs": [],
                    "origin": dict(line_origins[idx]),
                    "linked_issues": [],
                    "has_unverified_sources": False,
                    "inline_flags": [],
                    "raw_fields": {},
                    "start_line_idx": idx,
                }
                event_start_line_map[idx] = current_event

            current_event["raw_fields"][key] = val
            for m_ref in TRACK_B_REF_RE.finditer(val):
                ref_id = f"{m_ref.group(1).upper()}_{m_ref.group(2).lower()}"
                if ref_id not in current_event["track_b_refs"]:
                    current_event["track_b_refs"].append(ref_id)

            if "날짜" in key or "일시" in key:
                current_event["date_region"] = val
                if not current_event["start_date"]:
                    current_event["start_date"] = extract_first_date(val)
            elif "사건명" in key or "제목" in key:
                current_event["title"] = strip_md_bold(val)
            elif "배경" in key:
                current_event["background"] = val
            elif "전개" in key:
                current_event["development"] = val
            elif "결과" in key:
                current_event["result"] = val
            elif "주체" in key or "지휘관" in key:
                current_event["actors"] = val
            elif "군사 사건" in key:
                current_event["military_details"] = val
            elif "출처" in key:
                expanded = expand_source_ids(val)
                current_event["sources"] = expanded if expanded else ([val] if val else [])
            continue

        if current_event is not None:
            current_event.setdefault("extra_lines", []).append(s)
        else:
            orphan_lines.append({"line_num": idx + 1, "text": s, "origin": dict(line_origins[idx])})

    finalize_event()

    for idx, line in enumerate(lines):
        if anchor_style != "none" and idx in event_start_line_map:
            ev = event_start_line_map[idx]
            d_label = ev["start_date"] or month_key
            t_label = ev["title"] or "(제목 미기재)"
            annotated_lines.append("")
            if anchor_style == "html_tag":
                annotated_lines.append(f'<a id="{ev["anchor_id"]}"></a>')
                annotated_lines.append(f"#### [{d_label}] {t_label}")
            else:
                annotated_lines.append(f"#### [{d_label}] {t_label} {{#{ev['anchor_id']}}}")

        out_line = line
        if normalize_headings:
            s_line = line.strip()
            if re.match(r"^#\s+", s_line) and not re.match(r"^##", s_line):
                inner = re.sub(r"^\*\*(.*)\*\*$", r"\1", re.sub(r"^#\s+", "", s_line).strip())
                out_line = f"## {inner}"
            elif re.match(r"^##\s+", s_line) and not re.match(r"^###", s_line):
                inner = re.sub(r"^\*\*(.*)\*\*$", r"\1", re.sub(r"^##\s+", "", s_line).strip())
                out_line = f"### {inner}"
        annotated_lines.append(out_line)

    annotated_body = re.sub(r"\n{3,}", "\n\n", "\n".join(annotated_lines)).strip()
    return periods, orphan_lines, annotated_body


def build_bidirectional_backlinks(
    track_a_full_jsons: List[Dict[str, Any]],
    track_b_dir: Path,
) -> Dict[str, Any]:
    """Compute bidirectional Track A <-> Track B reference graph (dist_data/backlinks.json)."""
    a_to_b: Dict[str, List[Dict[str, str]]] = defaultdict(list)
    b_to_a: Dict[str, List[Dict[str, str]]] = defaultdict(list)

    for fj in track_a_full_jsons:
        doc_id = fj["meta"]["doc_id"]
        for per in fj.get("periods", []):
            for cat in per.get("categories", []):
                for ev in cat.get("events", []):
                    for ref in ev.get("track_b_refs", []):
                        cc = ref.split("_", 1)[0].upper()
                        slug = ref.split("_", 1)[1] if "_" in ref else ref
                        country = COUNTRY_CODE_TO_SLUG.get(cc, "")
                        gh_path = f"{country}/{slug}.md" if country else ref
                        a_to_b[ev["event_id"]].append({"doc_id": ref, "github_path": gh_path})
                        b_to_a[ref].append(
                            {
                                "track_a_doc": doc_id,
                                "event_id": ev["event_id"],
                                "date": ev["start_date"],
                                "title": ev["title"],
                                "anchor": ev["anchor"],
                            }
                        )

    # Also scan Track B merged markdown for cross-references to Track A or other Track B docs
    b_to_b: Dict[str, List[str]] = defaultdict(list)
    if track_b_dir.exists():
        for md_path in sorted(track_b_dir.rglob("*.md")):
            text = md_path.read_text(encoding="utf-8")
            rel = md_path.relative_to(track_b_dir).as_posix()
            refs = sorted(
                set(f"{m.group(1).upper()}_{m.group(2).lower()}" for m in TRACK_B_REF_RE.finditer(text))
            )
            if refs:
                b_to_b[rel] = refs

    return {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pipeline_version": PIPELINE_VERSION,
        "a_to_b": dict(a_to_b),
        "b_to_a": dict(b_to_a),
        "b_to_b": dict(b_to_b),
        "stats": {
            "track_a_events_with_b_refs": len(a_to_b),
            "track_b_docs_referenced_by_a": len(b_to_a),
            "track_b_docs_with_cross_refs": len(b_to_b),
        },
    }


def discover_track_a_docx(input_dir: Path) -> List[Dict[str, Any]]:
    """Find Track A .docx files under 01_track_a_timeline/ or input_dir directly."""
    base = input_dir / "01_track_a_timeline" if (input_dir / "01_track_a_timeline").exists() else input_dir
    discovered: List[Dict[str, Any]] = []
    if not base.exists():
        return discovered
    for p in sorted(base.rglob("*.docx")):
        if p.name.startswith("~$"):
            continue
        discovered.append(
            {
                "subfolder": p.parent.name,
                "title": p.stem.strip(),
                "path": str(p),
                "modifiedTime": datetime.fromtimestamp(p.stat().st_mtime, tz=timezone.utc).strftime(
                    "%Y-%m-%dT%H:%M:%SZ"
                ),
                "webViewLink": "",
            }
        )
    return discovered


def run_track_a_pipeline(
    input_dir: str | Path,
    control_dir: str | Path,
    repo_root: str | Path = REPO_ROOT,
    filter_keyword: str = "",
    skip_track_b: bool = False,
    anchor_style: str = "html_tag",
    digest_max_result_chars: int = 140,
) -> Dict[str, Any]:
    """Execute Track A pipeline (Stage 2 transition entry point)."""
    root = Path(repo_root)
    ensure_workspace_dirs(root)
    in_path = Path(input_dir)
    ctrl_path = Path(control_dir)

    master_issues_map, sync_meta = load_master_control_issues_combined(ctrl_path)
    discovered = discover_track_a_docx(in_path)
    groups = group_parts(discovered, "subfolder")
    target = [(k, v) for k, v in groups.items() if matches_filter(k[1], filter_keyword)]

    audit_results: List[Dict[str, Any]] = []
    all_full_jsons: List[Dict[str, Any]] = []
    manifest_entries: List[Dict[str, Any]] = []

    for (subfolder, base_key), parts in target:
        body_segments: List[Dict[str, Any]] = []
        source_entries: List[Dict[str, Any]] = []
        sources_header: Optional[List[str]] = None
        all_disc_rows: List[List[str]] = []
        disc_header: Optional[List[str]] = None
        issue_entries: List[Dict[str, Any]] = []
        all_extra_verify: List[str] = []
        part_meta_list: List[Dict[str, Any]] = []
        last_mod_candidates: List[str] = []
        input_full_chars = 0
        post_split_chars = 0
        input_body_chars = 0

        for p_idx, p in enumerate(parts, 1):
            raw_md = convert_docx_to_markdown(p["path"])
            cleaned = clean_gdocs_markdown(raw_md)
            unified_sha = sha256_short(cleaned)
            input_full_chars += norm_char_count(cleaned)

            meta_txt, body_txt, verify_txt = split_doc_sections(cleaned)
            post_split_chars += norm_char_count(meta_txt) + norm_char_count(body_txt) + norm_char_count(verify_txt)

            m_info = parse_meta_block(meta_txt)
            doc_last_mod = m_info["last_modified"] or p["modifiedTime"][:10]
            if doc_last_mod:
                last_mod_candidates.append(doc_last_mod)

            origin = {"part_title": p["title"], "drive_url": p.get("webViewLink", "")}
            part_meta_list.append(
                {
                    "title": p["title"],
                    "drive_url": p.get("webViewLink", ""),
                    "doc_last_modified": doc_last_mod,
                    "sha256": unified_sha,
                }
            )
            manifest_entries.append(
                {
                    "track": "A",
                    "doc_id": base_key,
                    "part_title": p["title"],
                    "sha256": unified_sha,
                    "sha256_basis": SHA256_BASIS,
                }
            )
            body_segments.append({"body_text": body_txt, "origin": origin})
            input_body_chars += norm_char_count(body_txt)

            prefix = f"P{p['part_num'] or p_idx}-" if len(parts) > 1 else ""
            v = parse_verification_block(verify_txt, part_prefix=prefix)
            if v["sources_header"] and sources_header is None:
                sources_header = v["sources_header"]
            for row in v["sources_rows"]:
                source_entries.append({"row": row, "origin": origin})
            if v["discrepancies_header"] and disc_header is None:
                disc_header = v["discrepancies_header"]
            all_disc_rows.extend(v["discrepancies_rows"])
            for iline in v["issues_lines"]:
                issue_entries.append({"line": iline, "origin": origin})
            all_extra_verify.extend(v["extra_notes"])

        merged_body_raw = "\n\n".join(s["body_text"] for s in body_segments if s["body_text"])
        is_monthly = bool(re.match(r"^\d{4}-\d{2}$", base_key))
        if is_monthly:
            periods, orphan_lines, annotated_body = parse_track_a_body(
                base_key, body_segments, anchor_style=anchor_style, normalize_headings=True
            )
        else:
            periods, orphan_lines, _ = parse_track_a_body(
                base_key, body_segments, anchor_style="none", normalize_headings=False
            )
            annotated_body = demote_headings_if_h1_present(merged_body_raw)

        all_events = [ev for per in periods for cat in per["categories"] for ev in cat["events"]]
        structured_sources, structured_issues, doc_inline_flags, sync_mismatches = (
            build_structured_sources_and_issues(
                base_key, "A", sources_header, source_entries, issue_entries, all_events, master_issues_map
            )
        )

        year_dir = base_key[:4] if re.match(r"^\d{4}-", base_key) else subfolder
        now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        fm_dict = {
            "doc_id": base_key,
            "track": "A",
            "subfolder": year_dir,
            "parts_merged": len(parts),
            "source_last_modified": max(last_mod_candidates) if last_mod_candidates else "",
            "event_count": len(all_events),
            "source_count": len(structured_sources),
            "issue_ids": sorted(set(i["issue_id"] for i in structured_issues)),
            "source_parts": part_meta_list,
            "sha256": sha256_short(merged_body_raw),
            "sha256_basis": SHA256_BASIS,
            "pipeline_version": PIPELINE_VERSION,
            "generated_at": now_iso,
        }
        verify_parts = ["\n---\n\n## 공통 하단 검증 블록 (전 파트 통합)"]
        if source_entries:
            verify_parts.append("\n### [출처 및 사료 검증]\n")
            verify_parts.append(build_markdown_table(sources_header, [e["row"] for e in source_entries]))
        if all_disc_rows:
            verify_parts.append("\n### [수치·사료 불일치 분석]\n")
            verify_parts.append(build_markdown_table(disc_header, all_disc_rows))
        if issue_entries:
            verify_parts.append("\n### [미해결 과제 및 검증 필요 항목]\n")
            verify_parts.append("\n".join(e["line"] for e in issue_entries))

        merged_md = (
            f"{format_yaml_frontmatter(fm_dict)}\n\n# {base_key} 통합 정본\n\n"
            f"{annotated_body}\n\n" + "\n".join(verify_parts).strip() + "\n"
        )

        # Write outputs
        md_dir = root / "content" / "track_a_timeline" / year_dir
        full_dir = root / "data" / "track_a" / "full_json" / year_dir
        digest_dir = root / "data" / "track_a" / "ai_digest" / year_dir
        md_dir.mkdir(parents=True, exist_ok=True)
        full_dir.mkdir(parents=True, exist_ok=True)
        digest_dir.mkdir(parents=True, exist_ok=True)

        (md_dir / f"{base_key}.md").write_text(merged_md, encoding="utf-8")

        digest_periods = []
        for p_idx, per in enumerate(periods, 1):
            flat = []
            for cat in per["categories"]:
                for ev in cat["events"]:
                    res_txt = ev["result"]
                    if digest_max_result_chars > 0 and len(res_txt) > digest_max_result_chars:
                        res_txt = res_txt[:digest_max_result_chars].rstrip() + "…"
                    flat.append(
                        {
                            "id": ev["event_id"],
                            "anchor": ev["anchor"],
                            "date": ev["start_date"],
                            "cat": cat["category"],
                            "title": ev["title"],
                            "result": res_txt,
                            "track_b_refs": ev["track_b_refs"],
                            "linked_issues": ev["linked_issues"],
                        }
                    )
            digest_periods.append(
                {
                    "step_hint": f"{base_key}-W{p_idx}",
                    "start_date": per["start_date"],
                    "end_date": per["end_date"],
                    "count": len(flat),
                    "events": flat,
                }
            )
        digest_payload = {
            "doc_id": base_key,
            "doc_path": f"content/track_a_timeline/{year_dir}/{base_key}.md",
            "total_events": len(all_events),
            "periods": digest_periods,
        }
        digest_json = {
            "pipeline_version": PIPELINE_VERSION,
            "digest_sha256": sha256_short(json.dumps(digest_payload, ensure_ascii=False, sort_keys=True)),
            **digest_payload,
        }
        full_json = {
            "meta": fm_dict,
            "periods": periods,
            "orphan_lines": orphan_lines,
            "verification": {
                "sources": structured_sources,
                "discrepancies": all_disc_rows,
                "issues": structured_issues,
                "inline_flags": doc_inline_flags,
                "sync_mismatches": sync_mismatches,
                "extra_notes": all_extra_verify,
            },
        }
        (full_dir / f"{base_key}.json").write_text(
            json.dumps(full_json, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        (digest_dir / f"{base_key}_digest.json").write_text(
            json.dumps(digest_json, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        all_full_jsons.append(full_json)

        split_ret = round(post_split_chars / input_full_chars * 100.0, 3) if input_full_chars else 100.0
        body_ret = (
            round(norm_char_count(merged_body_raw) / input_body_chars * 100.0, 3) if input_body_chars else 100.0
        )
        tbl_mm = check_table_column_consistency(merged_md)
        st = (
            "PASS"
            if (split_ret == 100.0 and body_ret == 100.0 and len(tbl_mm) == 0 and len(orphan_lines) == 0)
            else "CHECK_REQUIRED"
        )
        audit_results.append(
            {
                "doc_id": base_key,
                "track": "A",
                "parts_count": len(parts),
                "events_parsed": len(all_events),
                "split_retention_pct": split_ret,
                "body_retention_pct": body_ret,
                "table_column_mismatches": len(tbl_mm),
                "orphan_lines_count": len(orphan_lines),
                "status": st,
            }
        )

    backlinks = build_bidirectional_backlinks(all_full_jsons, root / "content" / "track_b_countries")
    (root / "dist_data" / "backlinks.json").write_text(
        json.dumps(backlinks, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Write Track A audit report (always generated, even on 0 docs in Stage 2 dry-run)
    report_json = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pipeline_version": PIPELINE_VERSION,
        "skip_track_b": skip_track_b,
        "docs_processed": len(audit_results),
        "all_pass": all(r["status"] == "PASS" for r in audit_results),
        "results": audit_results,
    }
    (root / "reports" / "audit_report_track_a.json").write_text(
        json.dumps(report_json, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    md_lines = [
        f"# WW2_Archive 조사 A 무결성 감사 리포트 ({report_json['generated_at']})",
        "",
        f"- `--skip-track-b`: `{skip_track_b}`",
        f"- 처리 문서 수: **{len(audit_results)}건**",
        f"- 역링크 추출: A→B 사건 **{backlinks['stats']['track_a_events_with_b_refs']}건**, B→B 교차참조 **{backlinks['stats']['track_b_docs_with_cross_refs']}건**",
        "",
    ]
    if audit_results:
        md_lines.extend(
            [
                "| 문서 ID | 파트 | 사건 | 분리 보존율 | 본문 보존율 | 표 열 불일치 | 고아 줄 | 상태 |",
                "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
            ]
        )
        for r in audit_results:
            md_lines.append(
                f"| {r['doc_id']} | {r['parts_count']} | {r['events_parsed']} | {r['split_retention_pct']}% | {r['body_retention_pct']}% | {r['table_column_mismatches']} | {r['orphan_lines_count']} | **{r['status']}** |"
            )
    else:
        md_lines.append("> 조사 A 원본 `.docx`가 투입되면 자동으로 1936~1945 연표 정본 및 타임라인 데이터가 빌드됩니다.")
    (root / "reports" / "audit_report_track_a.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    # Initialize timeline_steps.json placeholder if absent
    ts_path = root / "dist_data" / "timeline_steps.json"
    if not ts_path.exists():
        ts_path.write_text(
            json.dumps(
                {
                    "generated_at": report_json["generated_at"],
                    "pipeline_version": PIPELINE_VERSION,
                    "steps": [],
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    return {
        "audit": report_json,
        "backlinks": backlinks,
        "sync_meta": sync_meta,
    }
