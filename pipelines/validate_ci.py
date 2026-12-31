#!/usr/bin/env python3
"""Automated CI archive validator for GitHub Actions (.github/workflows/validate_archive.yml).

Checks 4 mandatory PR gates:
1. Audit reports (reports/audit_report_track_b.json, and track_a if populated): 100% PASS,
   split_retention_pct == 100.0, body_retention_pct == 100.0, table_column_mismatches == 0,
   orphan_lines_count == 0.
2. media/*.yaml `status: verified` immutability check against base git ref (blocks edit/delete).
3. content/track_b_countries/ <-> root INDEX.md exact 1:1 path consistency (154 documents).
4. scale_score strict validity (int 1..10 or None) across all category 16~19 JSON files.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
INDEX_LINK_RE = re.compile(r"\[[^\]]+\]\(([a-z\-]+/\d{2}-[a-z0-9\-]+\.md)\)")


def check_audit_reports(root: Path) -> List[str]:
    errors: List[str] = []
    tb_path = root / "reports" / "audit_report_track_b.json"
    if not tb_path.exists():
        return [f"Missing required Track B audit report: {tb_path}"]

    tb = json.loads(tb_path.read_text(encoding="utf-8"))
    if not tb.get("all_pass"):
        errors.append("reports/audit_report_track_b.json has all_pass != true")
    results = tb.get("results", [])
    if not results:
        errors.append("reports/audit_report_track_b.json contains 0 audited documents")
    for r in results:
        if r.get("status") != "PASS":
            errors.append(f"Audit FAIL for {r.get('doc_id')}: status={r.get('status')}")
        if r.get("split_retention_pct") != 100.0:
            errors.append(f"Split retention != 100.0% for {r.get('doc_id')}: {r.get('split_retention_pct')}")
        if r.get("body_retention_pct") != 100.0:
            errors.append(f"Body retention != 100.0% for {r.get('doc_id')}: {r.get('body_retention_pct')}")
        if r.get("table_column_mismatches", 0) != 0:
            errors.append(f"Table column mismatches != 0 for {r.get('doc_id')}: {r.get('table_column_mismatches')}")
        if r.get("orphan_lines_count", 0) != 0:
            errors.append(f"Orphan lines != 0 for {r.get('doc_id')}: {r.get('orphan_lines_count')}")

    ta_path = root / "reports" / "audit_report_track_a.json"
    if ta_path.exists():
        ta = json.loads(ta_path.read_text(encoding="utf-8"))
        if ta.get("docs_processed", 0) > 0 and not ta.get("all_pass"):
            errors.append("reports/audit_report_track_a.json has all_pass != true")
    return errors


def check_track_a_curations(root: Path) -> List[str]:
    """Gate 5: verify 100% event ID consistency across all 122 Track A curations when present."""
    curated_dir = root / "curated" / "track_a" / "timeline_v2"
    if not curated_dir.exists() or not any(curated_dir.rglob("*.json")):
        return []
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    from pipelines.track_a.validate_all_curations import validate_all_curations

    rep = validate_all_curations(root, write_report=False)
    errors: List[str] = []
    if not rep["all_pass"]:
        if rep["missing_curation_docs"]:
            errors.append(f"Missing curation files: {rep['missing_curation_docs'][:10]}")
        for r in rep["results"]:
            if r["status"] != "PASS":
                errors.append(
                    f"Curation FAIL {r['doc_id']}: missing={len(r['missing_event_ids'])} "
                    f"fabricated={len(r['fabricated_event_ids'])} dup={len(r['duplicate_event_ids'])}"
                )
    return errors


def check_verified_media_immutability(root: Path, base_ref: str) -> List[str]:
    errors: List[str] = []
    if not base_ref:
        return errors

    for rel in ("media/entity_photos.yaml", "media/timeline_photos.yaml"):
        proc = subprocess.run(
            ["git", "show", f"{base_ref}:{rel}"],
            cwd=str(root),
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            # File did not exist on base_ref yet -> nothing to violate
            continue
        base_data = yaml.safe_load(proc.stdout) or {}
        if not isinstance(base_data, dict):
            continue
        base_verified = {
            k: v for k, v in base_data.items() if isinstance(v, dict) and str(v.get("status", "")).lower() == "verified"
        }
        if not base_verified:
            continue

        cur_path = root / rel
        if not cur_path.exists():
            errors.append(f"Deleted media file containing {len(base_verified)} verified entries: {rel}")
            continue
        cur_data = yaml.safe_load(cur_path.read_text(encoding="utf-8")) or {}
        for k, bv in base_verified.items():
            if k not in cur_data:
                errors.append(f"Verified media entry DELETED in {rel}: {k}")
            elif cur_data[k] != bv:
                errors.append(f"Verified media entry MODIFIED in {rel}: {k}")
    return errors


EXTENSION_TRACK_B_PATH_RE = re.compile(
    r"^(?:espionage-overview\.md|[a-z\-]+/23-espionage-agents\.md)$"
)


def check_index_path_consistency(root: Path) -> List[str]:
    errors: List[str] = []
    index_path = root / "INDEX.md"
    if not index_path.exists():
        return ["Root INDEX.md is missing!"]

    expected_paths = sorted(set(INDEX_LINK_RE.findall(index_path.read_text(encoding="utf-8"))))
    if len(expected_paths) != 154:
        errors.append(f"Root INDEX.md expected 154 Track B paths, found {len(expected_paths)}")

    tb_dir = root / "content" / "track_b_countries"
    actual_all = sorted(p.relative_to(tb_dir).as_posix() for p in tb_dir.rglob("*.md"))
    actual_core = [p for p in actual_all if not EXTENSION_TRACK_B_PATH_RE.match(p)]

    missing = sorted(set(expected_paths) - set(actual_core))
    extra = sorted(set(actual_core) - set(expected_paths))
    if missing:
        errors.append(f"Missing {len(missing)} Track B markdown file(s) from INDEX.md: {missing[:10]}")
    if extra:
        errors.append(f"Unexpected {len(extra)} Track B markdown file(s) not in INDEX.md: {extra[:10]}")
    return errors


def check_scale_scores(root: Path) -> List[str]:
    errors: List[str] = []
    fj_root = root / "data" / "track_b" / "full_json"
    if not fj_root.exists():
        return [f"Missing {fj_root}"]

    checked_facilities = 0
    for json_path in sorted(fj_root.rglob("*.json")):
        if not re.match(r"^(16|17|18|19)-", json_path.name):
            continue
        data = json.loads(json_path.read_text(encoding="utf-8"))
        items = data.get("structured", {}).get("items", [])
        for fac in items:
            checked_facilities += 1
            for field in ("scale_score", "opening_scale_score"):
                val = fac.get(field)
                if val is None:
                    continue
                if isinstance(val, bool) or not isinstance(val, int) or not (1 <= val <= 10):
                    errors.append(
                        f"Invalid {field}={val!r} in {json_path.name} ({fac.get('name')}); must be int 1..10 or null"
                    )
    if checked_facilities == 0:
        errors.append("No facilities (categories 16~19) found in data/track_b/full_json/")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate WW2_Archive CI gates")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    parser.add_argument("--base-ref", default="", help="Base git ref for verified media immutability check")
    args = parser.parse_args()

    root = Path(args.repo_root).resolve()
    checks: Dict[str, List[str]] = {
        "1_audit_reports": check_audit_reports(root),
        "2_verified_media_lock": check_verified_media_immutability(root, args.base_ref),
        "3_index_md_consistency": check_index_path_consistency(root),
        "4_scale_score_validity": check_scale_scores(root),
        "5_track_a_curations_100pct": check_track_a_curations(root),
    }

    total_errors = 0
    for name, errs in checks.items():
        if errs:
            total_errors += len(errs)
            print(f"[FAIL] {name} ({len(errs)} issue(s)):")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"[PASS] {name}")

    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
