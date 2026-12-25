"""Local XLSX loader for active + archive WW2_Archive_MASTER_CONTROL workbooks.

Implements Colab v1.3 multi-sheet merging semantics:
- Loads all WW2_Archive_MASTER_CONTROL_ARCHIVE*.xlsx chronologically first.
- Loads active WW2_Archive_MASTER_CONTROL.xlsx last (active status always wins).
- Skips [ARCHIVE-POINTER] guide rows automatically.
- Exposes Track_B_Index, Track_A_Index, Cursor_Control, Research_Log, and combined Issues.
"""

from __future__ import annotations

import glob
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import openpyxl


def normalize_sheet_issue_status(raw_status: str) -> str:
    """Normalize Korean/English status labels to open / hold / resolved / ignore."""
    s = (raw_status or "").strip().lower()
    if not s:
        return "open"
    if "아카이브안내" in s or "archive" in s or "pointer" in s:
        return "ignore"
    if any(k in s for k in ("미해결", "미완료", "unresolved", "open", "진행중", "대기")):
        if "보류" not in s:
            return "open"
    if any(k in s for k in ("보류", "hold", "deferred", "pending_external")):
        return "hold"
    if any(k in s for k in ("해결", "완료", "resolved", "closed", "done")):
        return "resolved"
    return "open"


def _read_xlsx_sheet_rows(xlsx_path: str | Path, tab_name: str) -> List[List[str]]:
    wb = openpyxl.load_workbook(str(xlsx_path), data_only=True, read_only=True)
    try:
        if tab_name not in wb.sheetnames:
            return []
        ws = wb[tab_name]
        rows: List[List[str]] = []
        for row in ws.iter_rows(values_only=True):
            rows.append(["" if c is None else str(c) for c in row])
        return rows
    finally:
        wb.close()


def discover_control_workbooks(control_dir: str | Path) -> Tuple[Optional[Path], List[Path]]:
    """Find active MASTER_CONTROL workbook and sorted ARCHIVE workbooks in control_dir."""
    cdir = Path(control_dir)
    if not cdir.exists():
        return None, []
    all_xlsx = sorted(Path(p) for p in glob.glob(str(cdir / "*.xlsx")) if not os.path.basename(p).startswith("~$"))
    archives = sorted(
        [
            p
            for p in all_xlsx
            if "MASTER_CONTROL_ARCHIVE" in p.name.upper()
            or re.search(r"ARCHIVE[_\-]\d{4}", p.name, re.IGNORECASE)
        ],
        key=lambda p: p.name,
    )
    archive_set = set(archives)
    actives = [p for p in all_xlsx if p not in archive_set and "MASTER_CONTROL" in p.name.upper()]
    if not actives:
        actives = [p for p in all_xlsx if p not in archive_set]
    active = actives[0] if actives else None
    return active, archives


def parse_issues_rows_to_dict(rows: List[List[str]], source_sheet_name: str) -> Dict[str, Dict[str, Any]]:
    """Parse Issues_and_Discrepancies rows into {issue_id: record} (Colab v1.3 spec)."""
    parsed: Dict[str, Dict[str, Any]] = {}
    if not rows or len(rows) < 2:
        return parsed

    header = [str(c).strip() for c in rows[0]]

    def col_idx(candidates: List[str], default_i: int) -> int:
        for cand in candidates:
            for i, h in enumerate(header):
                if cand in h:
                    return i
        return default_i

    i_id = col_idx(["이슈ID", "이슈 ID", "ID"], 0)
    i_date = col_idx(["등록일"], 1)
    i_type = col_idx(["유형"], 2)
    i_track = col_idx(["관련트랙", "트랙"], 3)
    i_doc = col_idx(["관련문서", "문서"], 4)
    i_topic = col_idx(["항목", "주제"], 5)
    i_detail = col_idx(["상세내용", "출처별 수치"], 6)
    i_method = col_idx(["원인분석", "검증방법"], 7)
    i_status = col_idx(["상태"], 8)
    i_resolved = col_idx(["해결일"], 9)

    def safe_get(r: List[str], idx: int) -> str:
        return str(r[idx]).strip() if idx < len(r) and r[idx] is not None else ""

    for r in rows[1:]:
        raw_id = safe_get(r, i_id)
        if not raw_id or "ARCHIVE-POINTER" in raw_id.upper():
            continue
        m_id = re.search(r"(?:ISSUE|ISS)-\d+", raw_id.upper())
        if not m_id:
            continue
        issue_id = m_id.group(0)
        raw_st = safe_get(r, i_status)
        norm_st = normalize_sheet_issue_status(raw_st)
        if norm_st == "ignore":
            continue

        parsed[issue_id] = {
            "issue_id": issue_id,
            "registered_date": safe_get(r, i_date)[:10],
            "issue_type": safe_get(r, i_type),
            "track": safe_get(r, i_track),
            "related_doc": safe_get(r, i_doc),
            "topic": safe_get(r, i_topic),
            "detail": safe_get(r, i_detail),
            "method": safe_get(r, i_method),
            "raw_status": raw_st,
            "status": norm_st,
            "resolved_date": safe_get(r, i_resolved)[:10],
            "source_sheet": source_sheet_name,
        }
    return parsed


def load_master_control_issues_combined(
    control_dir: str | Path,
) -> Tuple[Dict[str, Dict[str, Any]], Dict[str, Any]]:
    """Combine all archive + active Issues_and_Discrepancies tabs (active overrides archive)."""
    active, archives = discover_control_workbooks(control_dir)
    combined: Dict[str, Dict[str, Any]] = {}
    sync_meta: Dict[str, Any] = {
        "enabled": True,
        "synced": False,
        "active_sheet": None,
        "archive_sheets": [],
        "by_sheet_counts": {},
        "total_unique_issues": 0,
        "overridden_by_active": 0,
        "errors": [],
    }

    for ash in archives:
        try:
            rows = _read_xlsx_sheet_rows(ash, "Issues_and_Discrepancies")
            parsed = parse_issues_rows_to_dict(rows, ash.stem)
            combined.update(parsed)
            sync_meta["archive_sheets"].append(ash.stem)
            sync_meta["by_sheet_counts"][ash.stem] = len(parsed)
        except Exception as exc:
            sync_meta["errors"].append(f"{ash.name}: {exc}")

    if active is not None:
        try:
            rows = _read_xlsx_sheet_rows(active, "Issues_and_Discrepancies")
            parsed = parse_issues_rows_to_dict(rows, active.stem)
            overridden = sum(1 for k in parsed if k in combined)
            combined.update(parsed)
            sync_meta["active_sheet"] = active.stem
            sync_meta["by_sheet_counts"][active.stem] = len(parsed)
            sync_meta["overridden_by_active"] = overridden
        except Exception as exc:
            sync_meta["errors"].append(f"{active.name}: {exc}")

    sync_meta["total_unique_issues"] = len(combined)
    sync_meta["synced"] = len(combined) > 0
    return combined, sync_meta


def load_track_b_index(control_dir: str | Path) -> List[Dict[str, Any]]:
    """Load the 154-row Track_B_Index from active MASTER_CONTROL workbook."""
    active, archives = discover_control_workbooks(control_dir)
    target = active or (archives[-1] if archives else None)
    if target is None:
        return []
    rows = _read_xlsx_sheet_rows(target, "Track_B_Index")
    if len(rows) < 2:
        return []

    records: List[Dict[str, Any]] = []
    for r in rows[1:]:
        if len(r) < 8:
            continue
        seq_raw = r[0].strip()
        if not seq_raw:
            continue
        try:
            seq = int(float(seq_raw))
        except ValueError:
            continue
        country_code = r[1].strip().upper()
        country_name = r[2].strip()
        cat_no = str(r[3]).strip()
        try:
            cat_no = f"{int(float(cat_no)):02d}"
        except ValueError:
            cat_no = cat_no.zfill(2)
        cat_name = r[4].strip()
        drive_doc_name = r[5].strip()
        github_path = r[6].strip().lstrip("/")
        country_slug = github_path.split("/")[0] if "/" in github_path else ""
        status = r[7].strip()
        sub_stage = r[8].strip() if len(r) > 8 else ""
        drive_url = r[9].strip() if len(r) > 9 else ""
        chars_raw = r[10].strip() if len(r) > 10 else ""
        last_mod = r[11].strip()[:10] if len(r) > 11 else ""
        notes = r[12].strip() if len(r) > 12 else ""

        # Extract per-part Drive links from notes if present
        part_urls: Dict[int, str] = {}
        for pm in re.finditer(r"Part\s*(\d+)[^:]*:\s*(https://docs\.google\.com/document/d/[^\s|]+)", notes):
            part_urls[int(pm.group(1))] = pm.group(2).strip()
        if drive_url and 1 not in part_urls:
            part_urls[1] = drive_url

        records.append(
            {
                "seq": seq,
                "country_code": country_code,
                "country_name": country_name,
                "country_slug": country_slug,
                "category_no": cat_no,
                "category_name": cat_name,
                "drive_doc_name": drive_doc_name,
                "github_path": github_path,
                "status": status,
                "sub_stage": sub_stage,
                "drive_url": drive_url,
                "part_urls": part_urls,
                "reported_chars": chars_raw,
                "last_modified": last_mod,
                "notes": notes,
            }
        )
    records.sort(key=lambda x: x["seq"])
    return records


def load_cursor_control(control_dir: str | Path) -> Dict[str, Any]:
    """Load Cursor_Control key-value snapshot from active MASTER_CONTROL workbook."""
    active, archives = discover_control_workbooks(control_dir)
    target = active or (archives[-1] if archives else None)
    if target is None:
        return {}
    rows = _read_xlsx_sheet_rows(target, "Cursor_Control")
    snapshot: Dict[str, Any] = {"source_workbook": target.name, "entries": []}
    for r in rows[1:]:
        if not r or not r[0].strip():
            continue
        snapshot["entries"].append(
            {
                "key": r[0].strip(),
                "value": r[1].strip() if len(r) > 1 else "",
                "description": r[2].strip() if len(r) > 2 else "",
            }
        )
    return snapshot


def load_research_log_combined(control_dir: str | Path, limit_recent: int = 80) -> Tuple[List[List[str]], List[str]]:
    """Load combined Research_Log rows across archives + active workbook."""
    active, archives = discover_control_workbooks(control_dir)
    header: List[str] = []
    by_id: Dict[str, List[str]] = {}
    ordered_ids: List[str] = []

    for wb_path in list(archives) + ([active] if active else []):
        rows = _read_xlsx_sheet_rows(wb_path, "Research_Log")
        if not rows:
            continue
        if not header:
            header = [c.strip() for c in rows[0]]
        for r in rows[1:]:
            if not r or not r[0].strip():
                continue
            lid = r[0].strip()
            if "ARCHIVE-POINTER" in lid.upper():
                continue
            if lid not in by_id:
                ordered_ids.append(lid)
            by_id[lid] = [c.strip() for c in r[: len(header)]]

    all_rows = [by_id[k] for k in ordered_ids]
    return all_rows[-limit_recent:], header
