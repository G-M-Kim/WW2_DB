#!/usr/bin/env python3
"""Merge active + 1st/2nd archive WW2_Archive_MASTER_CONTROL workbooks into a single SSOT.

Priority order on ID collision:
  Active (WW2_Archive_MASTER_CONTROL.xlsx) > 2nd Archive (2026-12-24) > 1st Archive (2026-12-22)

Outputs:
  - state/MASTER_CONTROL_MERGED.xlsx
  - issues/master_issues_all.json
  - issues/unverified_backlog.md (grouped into 수치불일치 / 아카이브·영상검증 / 원문미열람)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from pipelines.common.control_loader import (
    discover_control_workbooks,
    normalize_sheet_issue_status,
    parse_issues_rows_to_dict,
)
from pipelines.common.paths import REPO_ROOT, ensure_workspace_dirs


def _read_sheet_raw_rows(xlsx_path: Path, tab_name: str) -> List[List[Any]]:
    wb = openpyxl.load_workbook(str(xlsx_path), data_only=True, read_only=True)
    try:
        if tab_name not in wb.sheetnames:
            return []
        ws = wb[tab_name]
        rows: List[List[Any]] = []
        for row in ws.iter_rows(values_only=True):
            if any(c is not None and str(c).strip() != "" for c in row):
                rows.append(list(row))
        return rows
    finally:
        wb.close()


def _cell_str(val: Any) -> str:
    if val is None:
        return ""
    if isinstance(val, datetime):
        return val.strftime("%Y-%m-%d")
    return str(val).strip()


def _log_sort_key(log_id: str) -> Tuple[int, int, str]:
    m = re.search(r"LOG-(\d+)", log_id.upper())
    if m:
        return (0, int(m.group(1)), log_id)
    return (1, 0, log_id)


def _issue_sort_key(issue_id: str) -> Tuple[int, int, str]:
    m = re.match(r"^(ISS|ISSUE)-(\d+)$", issue_id.upper())
    if m:
        prefix_rank = 0 if m.group(1) == "ISS" else 1
        return (prefix_rank, int(m.group(2)), issue_id)
    return (2, 0, issue_id)


def classify_backlog_group(issue_type: str, topic: str = "", detail: str = "") -> str:
    """Classify an issue into the 3 standard backlog groups requested by the user."""
    t = re.sub(r"\s+", "", (issue_type or "")).lower()
    if "수치" in t or "불일치" in t:
        return "수치불일치"
    if "아카이브" in t or "영상" in t or "사진" in t:
        return "아카이브/영상검증"
    if "원문" in t or "검증대기" in t or "검증" in t:
        return "원문미열람"
    # Fallback check on topic/detail if issue_type is unusual
    combo = f"{topic} {detail}".lower()
    if "아카이브" in combo and ("사진" in combo or "영상" in combo or "카탈로그" in combo):
        return "아카이브/영상검증"
    if "수치" in combo or "불일치" in combo:
        return "수치불일치"
    return "원문미열람"


def _write_styled_sheet(wb: openpyxl.Workbook, title: str, header: List[str], rows: List[List[Any]]) -> None:
    ws = wb.create_sheet(title=title)
    header_fill = PatternFill(start_color="2F557F", end_color="2F557F", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")

    ws.append(header)
    for ci in range(1, len(header) + 1):
        cell = ws.cell(row=1, column=ci)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(vertical="center", horizontal="center")

    for r in rows:
        ws.append([_cell_str(c) for c in r[: len(header)]] + [""] * max(0, len(header) - len(r)))

    ws.freeze_panes = "A2"
    for ci in range(1, len(header) + 1):
        max_len = len(str(header[ci - 1]))
        for ri in range(2, min(len(rows) + 2, 100)):
            val = str(ws.cell(row=ri, column=ci).value or "")
            max_len = max(max_len, min(len(val), 52))
        ws.column_dimensions[get_column_letter(ci)].width = min(max(max_len + 3, 12), 56)


def merge_control_excels(
    control_dir: str | Path = REPO_ROOT / "_inputs" / "control",
    repo_root: str | Path = REPO_ROOT,
) -> Dict[str, Any]:
    """Merge active + archive MASTER_CONTROL workbooks cleanly (active > 2nd > 1st)."""
    root = Path(repo_root)
    ensure_workspace_dirs(root)
    cdir = Path(control_dir)

    active, archives = discover_control_workbooks(cdir)
    if active is None and not archives:
        raise FileNotFoundError(f"No MASTER_CONTROL .xlsx workbooks found in {cdir}")

    ordered_workbooks: List[Path] = list(archives) + ([active] if active is not None else [])
    primary_wb = active or archives[-1]

    # 1. Load static/latest sheets from active workbook (Cursor_Control, Track_A_Index, Track_B_Index)
    cursor_rows = _read_sheet_raw_rows(primary_wb, "Cursor_Control")
    if cursor_rows and (cursor_rows[0][0] is None or str(cursor_rows[0][0]).strip() == ""):
        cursor_rows[0][0] = "항목"
    track_a_rows = _read_sheet_raw_rows(primary_wb, "Track_A_Index")
    track_b_rows = _read_sheet_raw_rows(primary_wb, "Track_B_Index")

    # 2. Merge Research_Log across all 3 workbooks (1st -> 2nd -> Active; Active overrides duplicates)
    log_header: List[str] = []
    logs_by_id: Dict[str, List[str]] = {}
    log_source_counts: Dict[str, int] = {}
    log_overrides = 0

    for wb_path in ordered_workbooks:
        raw_rows = _read_sheet_raw_rows(wb_path, "Research_Log")
        if not raw_rows:
            continue
        if not log_header:
            log_header = [_cell_str(c) for c in raw_rows[0]]
        cnt = 0
        for r in raw_rows[1:]:
            rid = _cell_str(r[0]) if r else ""
            if not rid or "ARCHIVE-POINTER" in rid.upper() or "아카이브" in rid:
                continue
            m_log = re.search(r"LOG-\d+", rid.upper())
            norm_id = m_log.group(0) if m_log else rid
            if norm_id in logs_by_id:
                log_overrides += 1
            padded = [_cell_str(c) for c in r[: len(log_header)]] + [""] * max(0, len(log_header) - len(r))
            padded[0] = norm_id
            logs_by_id[norm_id] = padded
            cnt += 1
        log_source_counts[wb_path.stem] = cnt

    sorted_log_ids = sorted(logs_by_id.keys(), key=_log_sort_key)
    merged_log_rows = [logs_by_id[k] for k in sorted_log_ids]

    # 3. Merge Issues_and_Discrepancies across all 3 workbooks (1st -> 2nd -> Active; Active wins!)
    issues_header: List[str] = [
        "이슈ID", "등록일", "유형", "관련트랙", "관련문서",
        "항목/주제", "상세내용 및 출처별 수치", "원인분석 / 검증방법", "상태", "해결일",
    ]
    issues_by_id: Dict[str, Dict[str, Any]] = {}
    issues_source_counts: Dict[str, int] = {}
    issues_overrides = 0

    for wb_path in ordered_workbooks:
        raw_rows = _read_sheet_raw_rows(wb_path, "Issues_and_Discrepancies")
        if not raw_rows:
            continue
        str_rows = [[_cell_str(c) for c in r] for r in raw_rows]
        if str_rows and len(str_rows[0]) >= 10:
            issues_header = str_rows[0][:10]
        parsed = parse_issues_rows_to_dict(str_rows, wb_path.stem)
        issues_source_counts[wb_path.stem] = len(parsed)
        for iid, rec in parsed.items():
            prev_sheet = None
            if iid in issues_by_id:
                issues_overrides += 1
                prev_sheet = issues_by_id[iid].get("source_sheet")
            rec_enriched = {
                **rec,
                "track_code": "A" if (iid.startswith("ISS-") or "A" in rec.get("track", "").upper()) else "B",
                "backlog_group": classify_backlog_group(
                    rec.get("issue_type", ""), rec.get("topic", ""), rec.get("detail", "")
                ),
            }
            if prev_sheet:
                rec_enriched["overridden_from"] = prev_sheet
            issues_by_id[iid] = rec_enriched

    sorted_issue_ids = sorted(issues_by_id.keys(), key=_issue_sort_key)
    merged_issues_list = [issues_by_id[k] for k in sorted_issue_ids]

    merged_issue_excel_rows = [
        [
            it["issue_id"],
            it["registered_date"],
            it["issue_type"],
            it["track"],
            it["related_doc"],
            it["topic"],
            it["detail"],
            it["method"],
            it["raw_status"],
            it["resolved_date"],
        ]
        for it in merged_issues_list
    ]

    # 4. Write state/MASTER_CONTROL_MERGED.xlsx
    out_xlsx = root / "state" / "MASTER_CONTROL_MERGED.xlsx"
    out_wb = openpyxl.Workbook()
    out_wb.remove(out_wb.active)
    if cursor_rows:
        _write_styled_sheet(out_wb, "Cursor_Control", [_cell_str(c) for c in cursor_rows[0]], cursor_rows[1:])
    if track_a_rows:
        _write_styled_sheet(out_wb, "Track_A_Index", [_cell_str(c) for c in track_a_rows[0]], track_a_rows[1:])
    if track_b_rows:
        _write_styled_sheet(out_wb, "Track_B_Index", [_cell_str(c) for c in track_b_rows[0]], track_b_rows[1:])
    _write_styled_sheet(out_wb, "Research_Log", log_header, merged_log_rows)
    _write_styled_sheet(out_wb, "Issues_and_Discrepancies", issues_header, merged_issue_excel_rows)
    out_wb.save(str(out_xlsx))

    # 5. Compute stats & write issues/master_issues_all.json
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    status_counts = Counter(it["status"] for it in merged_issues_list)
    track_counts = Counter(it["track_code"] for it in merged_issues_list)
    unverified_items = [it for it in merged_issues_list if it["status"] in ("open", "hold")]
    group_counts = Counter(it["backlog_group"] for it in unverified_items)

    iss_nums = [int(m.group(1)) for iid in sorted_issue_ids if (m := re.match(r"^ISS-(\d+)$", iid))]
    issue_nums = [int(m.group(1)) for iid in sorted_issue_ids if (m := re.match(r"^ISSUE-(\d+)$", iid))]

    master_json = {
        "generated_at": now_iso,
        "source_workbooks_priority_low_to_high": [p.name for p in ordered_workbooks],
        "research_log_summary": {
            "total_unique_logs": len(merged_log_rows),
            "first_log_id": sorted_log_ids[0] if sorted_log_ids else "",
            "last_log_id": sorted_log_ids[-1] if sorted_log_ids else "",
            "overridden_duplicates": log_overrides,
            "by_workbook_counts": log_source_counts,
        },
        "issues_summary": {
            "total_unique_issues": len(merged_issues_list),
            "track_a_count": track_counts.get("A", 0),
            "track_a_id_range": f"ISS-{min(iss_nums):03d}~ISS-{max(iss_nums):03d}" if iss_nums else "",
            "track_b_count": track_counts.get("B", 0),
            "track_b_id_range": f"ISSUE-{min(issue_nums):03d}~ISSUE-{max(issue_nums):03d}" if issue_nums else "",
            "by_status": dict(status_counts),
            "unverified_open_plus_hold": len(unverified_items),
            "unverified_by_group": dict(group_counts),
            "overridden_duplicates": issues_overrides,
            "by_workbook_counts": issues_source_counts,
        },
        "issues": merged_issues_list,
    }
    out_json = root / "issues" / "master_issues_all.json"
    out_json.write_text(json.dumps(master_json, ensure_ascii=False, indent=2), encoding="utf-8")

    # 6. Write issues/unverified_backlog.md grouped by 수치불일치 / 아카이브·영상검증 / 원문미열람
    grouped: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for it in unverified_items:
        grouped[it["backlog_group"]].append(it)

    group_order = [
        ("수치불일치", "수치·사료 불일치 (교차검증 및 집계 기준 대조 필요)"),
        ("아카이브/영상검증", "아카이브 사진 ID · 영상 진위 검증 대기"),
        ("원문미열람", "1차 사료 원문 미열람 · 세부 페이지/문서번호 검증 대기"),
    ]

    md_lines = [
        f"# WW2_Archive 통합 미검증 백로그 (활성 + 1·2차 아카이브 3종 병합, {now_iso})",
        "",
        "## 종합 요약",
        f"- **병합 원본 (우선순위: 활성 > 2차 > 1차):** `{', '.join(p.name for p in reversed(ordered_workbooks))}`",
        f"- **Research_Log 통합:** 총 **{len(merged_log_rows):,}건** (`{master_json['research_log_summary']['first_log_id']}` ~ `{master_json['research_log_summary']['last_log_id']}`, 중복 최신 갱신 {log_overrides}건)",
        f"- **전체 이슈 통합:** 총 **{len(merged_issues_list):,}건** (조사 A `{master_json['issues_summary']['track_a_id_range']}` {track_counts.get('A', 0):,}건 + 조사 B `{master_json['issues_summary']['track_b_id_range']}` {track_counts.get('B', 0):,}건, 중복 최신 갱신 {issues_overrides}건)",
        f"- **상태 분포:** 미해결(`open`) **{status_counts.get('open', 0):,}건** · 보류(`hold`) **{status_counts.get('hold', 0):,}건** · 해결(`resolved`) **{status_counts.get('resolved', 0):,}건**",
        f"- **미검증 백로그 유형별 집계 (미해결+보류 {len(unverified_items):,}건):**",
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
            src_short = (
                "활성"
                if it["source_sheet"] == "WW2_Archive_MASTER_CONTROL"
                else ("2차아카이브" if "12-24" in it["source_sheet"] else "1차아카이브")
            )
            topic_s = (it["topic"] or "").replace("|", "\\|").replace("\n", " ")[:90]
            method_s = (it["method"] or "").replace("|", "\\|").replace("\n", " ")[:85]
            doc_s = (it["related_doc"] or "").replace("|", "\\|")
            md_lines.append(
                f"| {it['issue_id']} | {it['track_code']} | {it['status']} | {it['issue_type']} | "
                f"{doc_s} | {src_short} | {topic_s} | {method_s} |"
            )
        md_lines.append("")

    out_md = root / "issues" / "unverified_backlog.md"
    out_md.write_text("\n".join(md_lines), encoding="utf-8")

    return {
        "xlsx_path": str(out_xlsx),
        "json_path": str(out_json),
        "md_path": str(out_md),
        "summary": master_json["issues_summary"],
        "research_log_summary": master_json["research_log_summary"],
        "issues_by_id": issues_by_id,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Merge active + archive MASTER_CONTROL Excel workbooks")
    parser.add_argument("--control", default="_inputs/control", help="Directory containing the 3 MASTER_CONTROL .xlsx files")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    args = parser.parse_args(argv)

    res = merge_control_excels(control_dir=args.control, repo_root=args.repo_root)
    isum = res["summary"]
    lsum = res["research_log_summary"]
    print(f"[Control Merge PASS] MASTER_CONTROL_MERGED.xlsx written -> {res['xlsx_path']}")
    print(
        f"  Research_Log: {lsum['total_unique_logs']:,} unique ({lsum['first_log_id']}~{lsum['last_log_id']}, overrides={lsum['overridden_duplicates']})"
    )
    print(
        f"  Issues: {isum['total_unique_issues']:,} unique "
        f"(Track A {isum['track_a_id_range']}: {isum['track_a_count']:,} | Track B {isum['track_b_id_range']}: {isum['track_b_count']:,} | overrides={isum['overridden_duplicates']})"
    )
    print(
        f"  Backlog groups (open+hold={isum['unverified_open_plus_hold']:,}): {isum['unverified_by_group']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
