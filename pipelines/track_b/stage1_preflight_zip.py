"""Stage B1: Pre-flight validation of Track B raw .docx files against Track_B_Index.

Checks:
1. Active + archive MASTER_CONTROL .xlsx loading (154 Track_B_Index rows).
2. Missing indexed documents.
3. Missing/gap part numbers (e.g., _part1, _part3 without _part2).
4. Empty/corrupt .docx files (< 1,024 bytes).
5. Duplicate filenames / colliding part mappings.
   - Explicit Google Drive export duplicate artifacts (_DUPLICATE_UNUSED_* or *(1).docx
     when a canonical primary file exists) are detected, audited, and excluded cleanly
     (or escalated to hard failure with --strict-duplicates).
   - True filename/part collisions are ALWAYS hard errors.

On hard errors, outputs a detailed report and raises PreflightError unless --allow-partial is set.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from pipelines.common.control_loader import load_master_control_issues_combined, load_track_b_index
from pipelines.common.markdown_utils import PART_PATTERN
from pipelines.common.paths import REPO_ROOT, ensure_workspace_dirs

MIN_DOCX_BYTES = 1024
DRIVE_DUP_SUFFIX_RE = re.compile(r"^(?P<orig>.+?)\(\d+\)$")
UNUSED_DUP_PREFIX_RE = re.compile(r"^_DUPLICATE_UNUSED_", re.IGNORECASE)


class PreflightError(RuntimeError):
    """Raised when Stage B1 detects blocking input defects."""


def _find_track_b_root(input_dir: Path) -> Path:
    sub = input_dir / "02_track_b_countries"
    return sub if sub.exists() and sub.is_dir() else input_dir


def run_stage1_preflight(
    input_dir: str | Path,
    control_dir: str | Path,
    repo_root: str | Path = REPO_ROOT,
    allow_partial: bool = False,
    strict_duplicates: bool = False,
) -> Dict[str, Any]:
    """Validate Track B .docx inputs against Track_B_Index and return matched document plan."""
    root = Path(repo_root)
    ensure_workspace_dirs(root)
    in_root = _find_track_b_root(Path(input_dir))
    ctrl_dir = Path(control_dir)

    index_rows = load_track_b_index(ctrl_dir)
    _, sync_meta = load_master_control_issues_combined(ctrl_dir)

    errors: List[Dict[str, Any]] = []
    warnings: List[Dict[str, Any]] = []
    excluded_drive_duplicates: List[Dict[str, Any]] = []

    if not index_rows:
        errors.append(
            {
                "code": "MISSING_TRACK_B_INDEX",
                "message": f"Track_B_Index could not be loaded from {ctrl_dir}",
            }
        )

    if not in_root.exists():
        errors.append(
            {
                "code": "MISSING_INPUT_DIR",
                "message": f"Track B raw input directory does not exist: {in_root}",
            }
        )
        all_docx: List[Path] = []
    else:
        all_docx = sorted(p for p in in_root.rglob("*.docx") if not p.name.startswith("~$"))

    # 1. Check < 1KB empty/corrupt .docx files
    empty_files: List[Dict[str, Any]] = []
    for p in all_docx:
        sz = p.stat().st_size
        if sz < MIN_DOCX_BYTES:
            empty_files.append({"path": str(p), "name": p.name, "bytes": sz})
            errors.append(
                {
                    "code": "EMPTY_DOCX_FILE",
                    "path": str(p),
                    "name": p.name,
                    "bytes": sz,
                    "message": f"Empty/corrupt .docx (<{MIN_DOCX_BYTES}B): {p.name} ({sz} bytes)",
                }
            )

    # 2. Check exact duplicate basenames across folders
    basename_counts = Counter(p.name for p in all_docx)
    for bname, cnt in sorted(basename_counts.items()):
        if cnt > 1:
            dup_paths = [str(p) for p in all_docx if p.name == bname]
            errors.append(
                {
                    "code": "DUPLICATE_FILENAME",
                    "name": bname,
                    "paths": dup_paths,
                    "message": f"Duplicate filename detected ({cnt}x): {bname}",
                }
            )

    # Build quick lookup of existing stems per country for Drive (1) duplicate detection
    stems_by_country: Dict[str, set[str]] = defaultdict(set)
    for p in all_docx:
        stems_by_country[p.parent.name].add(p.stem)

    # 3. Classify files into canonical groups vs Drive duplicate artifacts
    grouped_files: Dict[Tuple[str, str], List[Dict[str, Any]]] = defaultdict(list)
    seen_part_slot: Dict[Tuple[str, str, int], Path] = {}

    for p in all_docx:
        if p.stat().st_size < MIN_DOCX_BYTES:
            continue
        country = p.parent.name
        stem = p.stem.strip()

        # Check explicit _DUPLICATE_UNUSED_ prefix
        if UNUSED_DUP_PREFIX_RE.match(stem):
            rec = {
                "reason": "explicit_unused_prefix",
                "country": country,
                "file": p.name,
                "path": str(p),
                "bytes": p.stat().st_size,
            }
            excluded_drive_duplicates.append(rec)
            if strict_duplicates:
                errors.append({"code": "DRIVE_DUPLICATE_ARTIFACT", **rec, "message": f"Unused duplicate file: {p.name}"})
            else:
                warnings.append({"code": "EXCLUDED_UNUSED_DUPLICATE", **rec})
            continue

        # Check Google Drive ZIP duplicate copy suffix e.g. foo(1).docx when foo.docx exists
        m_dup = DRIVE_DUP_SUFFIX_RE.match(stem)
        if m_dup and m_dup.group("orig").strip() in stems_by_country[country]:
            rec = {
                "reason": "drive_zip_copy_suffix",
                "country": country,
                "file": p.name,
                "primary_stem": m_dup.group("orig").strip(),
                "path": str(p),
                "bytes": p.stat().st_size,
            }
            excluded_drive_duplicates.append(rec)
            if strict_duplicates:
                errors.append({"code": "DRIVE_DUPLICATE_ARTIFACT", **rec, "message": f"Drive copy duplicate: {p.name}"})
            else:
                warnings.append({"code": "EXCLUDED_DRIVE_COPY", **rec})
            continue

        m_part = PART_PATTERN.match(stem)
        if m_part:
            base = m_part.group("base").strip()
            part_num = int(m_part.group("part"))
        else:
            base = stem
            part_num = 0

        slot = (country, base, part_num)
        if slot in seen_part_slot:
            errors.append(
                {
                    "code": "COLLIDING_PART_SLOT",
                    "country": country,
                    "base": base,
                    "part_num": part_num,
                    "paths": [str(seen_part_slot[slot]), str(p)],
                    "message": f"Duplicate part mapping for {country}/{base} part={part_num}",
                }
            )
            continue
        seen_part_slot[slot] = p

        grouped_files[(country, base)].append(
            {
                "title": stem,
                "base": base,
                "part_num": part_num,
                "path": str(p),
                "bytes": p.stat().st_size,
                "modifiedTime": datetime.fromtimestamp(p.stat().st_mtime, tz=timezone.utc).strftime(
                    "%Y-%m-%dT%H:%M:%SZ"
                ),
            }
        )

    # 4. Match against Track_B_Index (154 rows) & verify part continuity
    matched_docs: List[Dict[str, Any]] = []
    matched_keys = set()
    missing_docs: List[Dict[str, Any]] = []
    gap_part_docs: List[Dict[str, Any]] = []

    for idx_row in index_rows:
        key = (idx_row["country_slug"], idx_row["drive_doc_name"])
        parts = grouped_files.get(key)
        if not parts:
            missing_docs.append(
                {
                    "seq": idx_row["seq"],
                    "doc_id": idx_row["drive_doc_name"],
                    "github_path": idx_row["github_path"],
                }
            )
            errors.append(
                {
                    "code": "MISSING_DOCUMENT",
                    "seq": idx_row["seq"],
                    "doc_id": idx_row["drive_doc_name"],
                    "github_path": idx_row["github_path"],
                    "message": f"Missing indexed document #{idx_row['seq']}: {idx_row['github_path']} ({idx_row['drive_doc_name']})",
                }
            )
            continue

        parts_sorted = sorted(parts, key=lambda x: (x["part_num"], x["title"]))
        pnums = [p["part_num"] for p in parts_sorted]

        # Valid sequences: [0] (single file), [1, 2, ..., N], or [0, 2, ..., N] (base + _part2..N)
        has_gap = False
        if pnums != [0]:
            max_p = max(pnums)
            if pnums == list(range(1, max_p + 1)):
                has_gap = False
            elif pnums[0] == 0 and pnums[1:] == list(range(2, max_p + 1)):
                has_gap = False
            else:
                has_gap = True

        if has_gap:
            gap_rec = {
                "seq": idx_row["seq"],
                "doc_id": idx_row["drive_doc_name"],
                "country": idx_row["country_slug"],
                "found_parts": pnums,
                "files": [os.path.basename(p["path"]) for p in parts_sorted],
            }
            gap_part_docs.append(gap_rec)
            errors.append(
                {
                    "code": "MISSING_PART_NUMBER",
                    **gap_rec,
                    "message": f"Non-contiguous part numbers for {idx_row['drive_doc_name']}: found {pnums}",
                }
            )
            continue

        # Attach per-part Drive URLs if recorded in Track_B_Index notes
        part_urls = idx_row.get("part_urls", {})
        for idx_p, p_item in enumerate(parts_sorted, start=1):
            p_key = p_item["part_num"] if p_item["part_num"] > 0 else idx_p
            p_item["webViewLink"] = part_urls.get(p_key, idx_row.get("drive_url", ""))

        matched_keys.add(key)
        matched_docs.append({**idx_row, "parts": parts_sorted})

    # Detect unindexed extra groups
    unindexed_groups = sorted(set(grouped_files.keys()) - matched_keys)
    for ug in unindexed_groups:
        warnings.append(
            {
                "code": "UNINDEXED_DOCX_GROUP",
                "country": ug[0],
                "base": ug[1],
                "files": [os.path.basename(x["path"]) for x in grouped_files[ug]],
            }
        )

    report = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "input_dir": str(in_root),
        "control_dir": str(ctrl_dir),
        "allow_partial": allow_partial,
        "strict_duplicates": strict_duplicates,
        "master_sheet_sync": sync_meta,
        "summary": {
            "indexed_docs": len(index_rows),
            "total_docx_scanned": len(all_docx),
            "matched_docs": len(matched_docs),
            "matched_parts": sum(len(d["parts"]) for d in matched_docs),
            "missing_docs_count": len(missing_docs),
            "gap_part_docs_count": len(gap_part_docs),
            "empty_files_count": len(empty_files),
            "excluded_drive_duplicates_count": len(excluded_drive_duplicates),
            "hard_errors_count": len(errors),
            "warnings_count": len(warnings),
            "passed": len(errors) == 0,
        },
        "errors": errors,
        "warnings": warnings,
        "excluded_drive_duplicates": excluded_drive_duplicates,
        "missing_docs": missing_docs,
        "gap_part_docs": gap_part_docs,
        "empty_files": empty_files,
    }

    report_path = root / "state" / "preflight_track_b.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    if errors and not allow_partial:
        detail_lines = [f"  - [{e['code']}] {e['message']}" for e in errors[:20]]
        if len(errors) > 20:
            detail_lines.append(f"  ... and {len(errors) - 20} more errors (see {report_path})")
        raise PreflightError(
            f"Stage B1 Pre-flight FAILED with {len(errors)} blocking error(s):\n" + "\n".join(detail_lines)
        )

    return {
        "report": report,
        "matched_docs": matched_docs,
        "index_rows": index_rows,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Stage B1: Track B Pre-flight validation")
    parser.add_argument("--input", default="_inputs/track_b_raw", help="Track B raw .docx directory")
    parser.add_argument("--control", default="_inputs/control", help="MASTER_CONTROL .xlsx directory")
    parser.add_argument("--allow-partial", action="store_true", help="Skip broken/missing items instead of aborting")
    parser.add_argument("--strict-duplicates", action="store_true", help="Treat Drive (1)/_DUPLICATE_UNUSED_ files as fatal")
    args = parser.parse_args(argv)

    try:
        res = run_stage1_preflight(
            input_dir=args.input,
            control_dir=args.control,
            allow_partial=args.allow_partial,
            strict_duplicates=args.strict_duplicates,
        )
    except PreflightError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    s = res["report"]["summary"]
    print(
        f"[Stage B1 PASS] matched={s['matched_docs']}/{s['indexed_docs']} docs "
        f"({s['matched_parts']} parts) | excluded_drive_dups={s['excluded_drive_duplicates_count']} "
        f"| errors={s['hard_errors_count']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
