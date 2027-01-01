#!/usr/bin/env python3
"""Stage 5 Deep Research Patch Applicator (`patches/incoming/` -> `content/supplements/` + `patches/applied/`).

Strictly obeys AGENTS.md Section 1, Section 4, and Section 5:
- NEVER modifies canonical `content/track_a_timeline/` or `content/track_b_countries/` Markdown files.
- Supports BOTH `.md` and Google Docs-exported `.docx` reports in `patches/incoming/`.
- Auto-detects Brief ID (`DR-T[123]-[AB]-NNNN`) from report content or manifest issue-ID matching.
- Parses all structured `### [ISS-xxx] 최종 검증 패치` / `### [ISSUE-xxx] 최종 검증 패치` blocks.
- Writes verified supplement override files to `content/supplements/{track_a,track_b}/{ISSUE-ID}_verified.md`
  for BOTH `resolved` AND `in_progress` (partial verified) blocks so every verified primary source and
  comparative discrepancy analysis immediately surfaces in Wiki & Timeline without touching canonical `.md`.
- Updates `issues/master_issues_all.json` and refreshes `issues/unverified_backlog.md`.
- Archives processed reports as clean Markdown in `patches/applied/{Brief_ID}.md` and moves raw binary
  `.docx` files to gitignored `_inputs/applied_dr_docx/` (never committing raw `.docx` to Git).
- Re-runs `generate_dr_briefs()` to refresh `tools/brief_launcher.html` progress & remaining queue.

Usage:
  python pipelines/common/apply_dr_patch.py --dry-run
  python pipelines/common/apply_dr_patch.py
  python pipelines/common/apply_dr_patch.py --file patches/incoming/DR-T1-A-0001.md
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from pipelines.common.docx_converter import convert_docx_to_markdown
from pipelines.common.generate_dr_briefs import generate_dr_briefs, resolve_issue_target_doc
from pipelines.common.paths import REPO_ROOT

PATCH_HEADER_RE = re.compile(
    r"^#{2,4}\s+\*{0,2}\[?((?:ISS|ISSUE)-\d+)\]?\s*최종\s*검증\s*패치\*{0,2}",
    re.MULTILINE | re.IGNORECASE,
)
VERDICT_RE = re.compile(
    r"판정\s*:?\s*\*{0,2}\s*`?(resolved|in_progress|deferred)`?",
    re.IGNORECASE,
)
BRIEF_ID_RE = re.compile(r"\b(DR-T[123]-[AB]-\d{4})\b", re.IGNORECASE)
SUP_SRC_ID_RE = re.compile(r"\|\s*(SUP-S\d+)\s*\|", re.IGNORECASE)


def parse_patch_blocks(markdown_text: str) -> List[Dict[str, Any]]:
    """Extract structured `### [ISSUE-ID] 최종 검증 패치` blocks from a Deep Research report."""
    matches = list(PATCH_HEADER_RE.finditer(markdown_text or ""))
    blocks: List[Dict[str, Any]] = []
    for idx, m in enumerate(matches):
        issue_id = m.group(1).upper()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(markdown_text)
        body = markdown_text[start:end].strip()

        vm = VERDICT_RE.search(body)
        verdict = vm.group(1).lower() if vm else "in_progress"

        # Extract concise verification summary if present
        summary_text = ""
        sm = re.search(r"-\s*\*\*검증\s*요약:\*\*\s*(.+?)(?=\n-\s*\*\*|\Z)", body, re.DOTALL)
        if sm:
            summary_text = re.sub(r"\s+", " ", sm.group(1)).strip()

        source_ids = sorted(set(x.upper() for x in SUP_SRC_ID_RE.findall(body)))
        source_rows = [
            ln.strip()
            for ln in body.splitlines()
            if ln.strip().startswith("|")
            and not re.match(r"^\|[\s:\-\|]+\|$", ln.strip())
            and "문서명" not in ln
            and "출처별 수치" not in ln
        ]

        blocks.append(
            {
                "issue_id": issue_id,
                "verdict": verdict,
                "summary": summary_text,
                "source_ids": source_ids,
                "body_markdown": body,
                "source_rows_count": len(source_rows),
            }
        )
    return blocks


def _detect_brief_id(
    fpath: Path,
    markdown_text: str,
    block_issue_ids: List[str],
    manifest_briefs: List[Dict[str, Any]],
) -> str:
    """Resolve canonical Brief ID from filename, report content, or manifest issue-ID overlap."""
    m_stem = BRIEF_ID_RE.search(fpath.stem)
    if m_stem:
        return m_stem.group(1).upper()
    m_body = BRIEF_ID_RE.search(markdown_text or "")
    if m_body:
        return m_body.group(1).upper()

    # Fallback: best overlap against tools/briefs_manifest.json
    bset = set(block_issue_ids)
    best_id = ""
    best_score = 0
    for b in manifest_briefs:
        overlap = len(bset & set(b.get("issue_ids") or []))
        if overlap > best_score:
            best_score = overlap
            best_id = str(b.get("brief_id") or "").upper()
    if best_id:
        return best_id
    return re.sub(r"[^A-Za-z0-9_\-]", "_", fpath.stem).strip("_").upper() or "DR-PATCH"


def _rewrite_unverified_backlog_md(root: Path, master_data: Dict[str, Any], now_iso: str) -> None:
    """Keep issues/unverified_backlog.md synchronized after master_issues_all.json status updates."""
    issues = master_data.get("issues") or []
    status_counts = Counter(str(i.get("status") or "open") for i in issues)
    track_counts = Counter(str(i.get("track_code") or "B") for i in issues)
    unverified = [i for i in issues if str(i.get("status") or "open") != "resolved"]

    grouped: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for it in unverified:
        grouped[str(it.get("backlog_group") or "원문미열람")].append(it)

    group_order = [
        ("수치불일치", "수치·사료 불일치 (교차검증 및 집계 기준 대조 필요)"),
        ("아카이브/영상검증", "아카이브 사진 ID · 영상 진위 검증 대기"),
        ("원문미열람", "1차 사료 원문 미열람 · 세부 페이지/문서번호 검증 대기"),
    ]

    rlog = master_data.get("research_log_summary") or {}
    isum = master_data.get("issues_summary") or {}
    md_lines = [
        f"# WW2_Archive 통합 미검증 백로그 (딥리서치 패치 반영 최신화, {now_iso})",
        "",
        "## 종합 요약",
        f"- **Research_Log 통합:** 총 **{rlog.get('total_unique_logs', 0):,}건** (`{rlog.get('first_log_id', '')}` ~ `{rlog.get('last_log_id', '')}`)",
        f"- **전체 이슈 통합:** 총 **{len(issues):,}건** (조사 A `{isum.get('track_a_id_range', 'ISS-001~ISS-1491')}` {track_counts.get('A', 0):,}건 + 조사 B `{isum.get('track_b_id_range', 'ISSUE-001~ISSUE-981')}` {track_counts.get('B', 0):,}건)",
        f"- **상태 분포:** 미해결(`open`) **{status_counts.get('open', 0):,}건** · 보류(`hold`) **{status_counts.get('hold', 0):,}건** · 해결(`resolved`) **{status_counts.get('resolved', 0):,}건**",
        f"- **미검증 백로그 유형별 집계 (미해결+보류 {len(unverified):,}건):**",
        f"  - `수치불일치`: **{len(grouped['수치불일치']):,}건**",
        f"  - `아카이브/영상검증`: **{len(grouped['아카이브/영상검증']):,}건**",
        f"  - `원문미열람`: **{len(grouped['원문미열람']):,}건**",
        "",
    ]

    for g_key, g_title in group_order:
        items = grouped.get(g_key, [])
        md_lines.append(f"## [{g_key}] {g_title} ({len(items):,}건)")
        md_lines.append("")
        md_lines.append("| 이슈 ID | 트랙 | 상태 | 유형 | 관련문서 | 출처 시트 | 항목/주제 | 검증 방법 요약 |")
        md_lines.append("| :--- | :---: | :---: | :--- | :--- | :--- | :--- | :--- |")
        for it in items:
            src_sheet = str(it.get("source_sheet") or "")
            src_short = (
                "활성"
                if src_sheet == "WW2_Archive_MASTER_CONTROL"
                else ("2차아카이브" if "12-24" in src_sheet else "1차아카이브")
            )
            topic_s = str(it.get("topic") or "").replace("|", "\\|").replace("\n", " ")[:90]
            method_s = str(it.get("method") or "").replace("|", "\\|").replace("\n", " ")[:85]
            doc_s = str(it.get("related_doc") or "").replace("|", "\\|")
            st_lbl = str(it.get("status") or "open")
            if it.get("dr_patch_status") == "in_progress":
                st_lbl = "open (DR 1차보강)"
            md_lines.append(
                f"| {it['issue_id']} | {it.get('track_code', '')} | {st_lbl} | {it.get('issue_type', '')} | "
                f"{doc_s} | {src_short} | {topic_s} | {method_s} |"
            )
        md_lines.append("")

    (root / "issues" / "unverified_backlog.md").write_text("\n".join(md_lines), encoding="utf-8")


def apply_incoming_patches(
    repo_root: Path = REPO_ROOT,
    single_file: Optional[Path] = None,
    dry_run: bool = False,
    refresh_briefs: bool = True,
) -> Dict[str, Any]:
    root = Path(repo_root).resolve()
    incoming_dir = root / "patches" / "incoming"
    applied_dir = root / "patches" / "applied"
    docx_archive_dir = root / "_inputs" / "applied_dr_docx"
    master_path = root / "issues" / "master_issues_all.json"
    manifest_path = root / "tools" / "briefs_manifest.json"

    incoming_dir.mkdir(parents=True, exist_ok=True)
    applied_dir.mkdir(parents=True, exist_ok=True)

    if not master_path.exists():
        raise FileNotFoundError(f"Missing {master_path}")

    master_data = json.loads(master_path.read_text(encoding="utf-8"))
    issues_by_id = {str(it["issue_id"]).upper(): it for it in master_data.get("issues", [])}
    manifest_briefs = (
        json.loads(manifest_path.read_text(encoding="utf-8")).get("briefs", [])
        if manifest_path.exists()
        else []
    )

    if single_file is not None:
        files = [Path(single_file).resolve()]
    else:
        files = sorted(
            p
            for p in incoming_dir.iterdir()
            if p.is_file() and p.suffix.lower() in (".md", ".docx") and not p.name.startswith("~$")
        )

    now_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    summary: Dict[str, Any] = {
        "dry_run": dry_run,
        "files_scanned": len(files),
        "files_applied": 0,
        "patches_resolved": 0,
        "patches_in_progress": 0,
        "patches_deferred": 0,
        "applied_reports": [],
        "supplements_written": [],
        "warnings": [],
    }

    for fpath in files:
        if fpath.suffix.lower() == ".docx":
            text = convert_docx_to_markdown(fpath)
        else:
            text = fpath.read_text(encoding="utf-8")

        blocks = parse_patch_blocks(text)
        if not blocks:
            summary["warnings"].append(f"{fpath.name}: no `### [ISS/ISSUE-xxx] 최종 검증 패치` blocks found; skipped.")
            continue

        block_issue_ids = [b["issue_id"] for b in blocks]
        brief_id = _detect_brief_id(fpath, text, block_issue_ids, manifest_briefs)

        file_had_valid_block = False
        file_issue_results: List[Dict[str, str]] = []
        for blk in blocks:
            iid = blk["issue_id"]
            verdict = blk["verdict"]
            iss = issues_by_id.get(iid)
            if not iss:
                summary["warnings"].append(f"{fpath.name}: unknown issue_id {iid}")
                continue
            file_had_valid_block = True
            target = resolve_issue_target_doc(iss)
            track_sub = "track_a" if target["track"] == "A" else "track_b"
            rel_target = (
                target["doc_path"]
                .replace("content/track_b_countries/", "")
                .replace("content/track_a_timeline/", "")
            )

            # Write verified supplement override file for BOTH resolved & in_progress (partial verification)
            if verdict in ("resolved", "in_progress"):
                supp_rel = f"content/supplements/{track_sub}/{iid}_verified.md"
                supp_path = root / supp_rel
                sources_yaml = json.dumps(blk["source_ids"], ensure_ascii=False)
                badge_label = "1차 사료 검증 확정" if verdict == "resolved" else "1차 딥리서치 보강 (오프라인 원문 잔여)"
                supp_md = (
                    "---\n"
                    f'issue_id: "{iid}"\n'
                    f'brief_id: "{brief_id}"\n'
                    f'target_doc: "{target["doc_id"]}"\n'
                    f'github_path: "{rel_target}"\n'
                    f'verdict: "{verdict}"\n'
                    f'verified_at: "{now_date}"\n'
                    f'source_report: "patches/applied/{brief_id}.md"\n'
                    f"sources: {sources_yaml}\n"
                    "---\n\n"
                    f"## [{iid}] 딥리서치 {badge_label} ({brief_id})\n\n"
                    f"{blk['body_markdown']}\n"
                )
                summary["supplements_written"].append(supp_rel)
                if not dry_run:
                    supp_path.parent.mkdir(parents=True, exist_ok=True)
                    supp_path.write_text(supp_md, encoding="utf-8")

            if verdict == "resolved":
                summary["patches_resolved"] += 1
                if not dry_run:
                    iss["status"] = "resolved"
                    iss["raw_status"] = "해결"
                    iss["resolved_date"] = now_date
                    iss["dr_patch_status"] = "resolved"
                    iss["dr_brief_id"] = brief_id
                    iss["supplement_file"] = f"content/supplements/{track_sub}/{iid}_verified.md"
            elif verdict == "deferred":
                summary["patches_deferred"] += 1
                if not dry_run:
                    iss["status"] = "hold"
                    iss["raw_status"] = "보류(오프라인 사료 필요)"
                    iss["dr_patch_status"] = "deferred"
                    iss["dr_brief_id"] = brief_id
            else:
                summary["patches_in_progress"] += 1
                if not dry_run:
                    iss["dr_patch_status"] = "in_progress"
                    iss["dr_brief_id"] = brief_id
                    iss["last_verified_at"] = now_date
                    iss["supplement_file"] = f"content/supplements/{track_sub}/{iid}_verified.md"

            file_issue_results.append({"issue_id": iid, "target_doc": target["doc_id"], "verdict": verdict})

        if file_had_valid_block:
            summary["files_applied"] += 1
            applied_md_rel = f"patches/applied/{brief_id}.md"
            summary["applied_reports"].append(
                {
                    "source_file": fpath.name,
                    "brief_id": brief_id,
                    "applied_md": applied_md_rel,
                    "issues": file_issue_results,
                }
            )
            if not dry_run:
                header = (
                    "---\n"
                    f'brief_id: "{brief_id}"\n'
                    f'original_filename: "{fpath.name}"\n'
                    f'applied_at: "{now_iso}"\n'
                    f"issue_ids: {json.dumps([x['issue_id'] for x in file_issue_results], ensure_ascii=False)}\n"
                    "---\n\n"
                )
                (root / applied_md_rel).write_text(header + text, encoding="utf-8")
                if fpath.suffix.lower() == ".docx":
                    # Archive raw binary .docx under gitignored _inputs/applied_dr_docx/
                    docx_archive_dir.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(fpath), str(docx_archive_dir / fpath.name))
                else:
                    fpath.unlink()

    if not dry_run and summary["files_applied"] > 0:
        st_counts = {"open": 0, "hold": 0, "resolved": 0}
        for it in master_data.get("issues", []):
            s = str(it.get("status") or "open")
            st_counts[s] = st_counts.get(s, 0) + 1
        master_data["generated_at"] = now_iso
        if isinstance(master_data.get("issues_summary"), dict):
            master_data["issues_summary"]["status_counts"] = st_counts
            master_data["issues_summary"]["unverified_open_plus_hold"] = st_counts["open"] + st_counts["hold"]
        master_path.write_text(json.dumps(master_data, ensure_ascii=False, indent=2), encoding="utf-8")
        _rewrite_unverified_backlog_md(root, master_data, now_iso)

        if refresh_briefs:
            generate_dr_briefs(root)

    return summary


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Apply Stage 4 Deep Research patch reports from patches/incoming/")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    parser.add_argument("--file", default=None, help="Apply a single patch file instead of all patches/incoming/*")
    parser.add_argument("--dry-run", action="store_true", help="Parse and preview changes without modifying files")
    parser.add_argument("--no-refresh", action="store_true", help="Skip regenerating tools/brief_launcher.html")
    args = parser.parse_args(argv)

    res = apply_incoming_patches(
        repo_root=Path(args.repo_root),
        single_file=Path(args.file) if args.file else None,
        dry_run=args.dry_run,
        refresh_briefs=not args.no_refresh,
    )
    mode = "DRY-RUN" if res["dry_run"] else "APPLIED"
    print(
        f"[DR Patch {mode}] files={res['files_applied']}/{res['files_scanned']} | "
        f"resolved={res['patches_resolved']} | in_progress={res['patches_in_progress']} | "
        f"deferred={res['patches_deferred']} | supplements={len(res['supplements_written'])}"
    )
    for rep in res["applied_reports"]:
        iss_s = ", ".join(f"{x['issue_id']}({x['verdict']})" for x in rep["issues"])
        print(f"  - {rep['brief_id']} <- {rep['source_file']} -> {iss_s}")
    for w in res["warnings"]:
        print(f"  [WARN] {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
