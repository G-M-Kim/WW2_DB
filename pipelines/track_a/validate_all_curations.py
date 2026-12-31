#!/usr/bin/env python3
"""Cross-validate all 122 Track A timeline curations against data/track_a/full_json/.

Verifies:
1. Every expected period exists: Prologue (PRE-01~04), 1936-01 ~ 1945-12 (120 months), Epilogue (POST-01).
2. 100% event ID consistency between curated/track_a/timeline_v2/ and data/track_a/full_json/:
   - missing_event_ids == []
   - fabricated_event_ids == []
   - duplicate_event_ids == []
3. Every step has valid step_id, date_badge, spine_title, and media block.
4. Outputs reports/curation_validation_report.{json,md} and exits non-zero on any failure.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from pipelines.common.paths import REPO_ROOT


def load_full_json_events(full_json_root: Path) -> Dict[str, List[str]]:
    """Return {doc_id: [event_id, ...]} across all 125 Track A full_json documents."""
    events_by_doc: Dict[str, List[str]] = {}
    for path in sorted(full_json_root.rglob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        doc_id = str(data.get("meta", {}).get("doc_id") or path.stem)
        ids: List[str] = []
        if data.get("periods"):
            for per in data["periods"]:
                for cat in per.get("categories", []):
                    for ev in cat.get("events", []):
                        eid = str(ev.get("event_id") or "").strip()
                        if eid:
                            ids.append(eid)
        if data.get("narrative_sections"):
            for sec in data["narrative_sections"]:
                eid = str(sec.get("event_id") or sec.get("section_id") or "").strip()
                if eid:
                    ids.append(eid)
        events_by_doc[doc_id] = ids
    return events_by_doc


def discover_curation_files(curated_root: Path) -> List[Path]:
    """Return all curation JSON files sorted cleanly: Prologue -> 1936-01..1945-12 -> Epilogue."""
    files = list(curated_root.rglob("*.json"))

    def _sort_key(p: Path) -> Tuple[int, str]:
        name = p.name.lower()
        parent = p.parent.name.lower()
        if parent == "prologue" or "prologue" in name:
            return (0, name)
        if parent == "epilogue" or "epilogue" in name:
            return (2, name)
        return (1, f"{parent}/{name}")

    return sorted(files, key=_sort_key)


def extract_curated_event_ids(curation_data: Dict[str, Any]) -> Tuple[List[str], Dict[str, int]]:
    """Collect all accounted event IDs across featured_tier3, accordion_tier12, merged_event_ids, merged_duplicates."""
    all_ids: List[str] = []
    counts = {"steps": 0, "tier3": 0, "tier2": 0, "tier1": 0, "merged": 0}
    seen_merged: Set[str] = set()

    for step in curation_data.get("steps", []):
        counts["steps"] += 1
        for ev in step.get("featured_tier3", []) or []:
            eid = str(ev.get("event_id") or "").strip()
            if eid:
                all_ids.append(eid)
                counts["tier3"] += 1
            for mid in ev.get("merged_event_ids") or []:
                ms = str(mid).strip()
                if ms and ms != eid and ms not in seen_merged:
                    seen_merged.add(ms)
                    all_ids.append(ms)
                    counts["merged"] += 1

        for ev in step.get("accordion_tier12", []) or []:
            eid = str(ev.get("event_id") or "").strip()
            if eid:
                all_ids.append(eid)
                imp = int(ev.get("importance") or 1)
                if imp == 2:
                    counts["tier2"] += 1
                else:
                    counts["tier1"] += 1
            for mid in ev.get("merged_event_ids") or []:
                ms = str(mid).strip()
                if ms and ms != eid and ms not in seen_merged:
                    seen_merged.add(ms)
                    all_ids.append(ms)
                    counts["merged"] += 1

        for md in step.get("merged_duplicates", []) or []:
            if isinstance(md, dict):
                ms = str(md.get("event_id") or "").strip()
            else:
                ms = str(md).strip()
            if ms and ms not in seen_merged:
                seen_merged.add(ms)
                all_ids.append(ms)
                counts["merged"] += 1

    return all_ids, counts


def validate_all_curations(repo_root: Path = REPO_ROOT, write_report: bool = True) -> Dict[str, Any]:
    root = Path(repo_root).resolve()
    full_json_root = root / "data" / "track_a" / "full_json"
    curated_root = root / "curated" / "track_a" / "timeline_v2"

    fj_events = load_full_json_events(full_json_root)
    curation_files = discover_curation_files(curated_root)

    expected_months = [f"{y}-{m:02d}" for y in range(1936, 1946) for m in range(1, 13)]
    expected_doc_ids = ["PROLOGUE"] + expected_months + ["POST-01"]

    results: List[Dict[str, Any]] = []
    seen_doc_ids: Set[str] = set()
    total_steps = 0
    total_source_events = 0
    total_tier3 = 0
    total_tier2 = 0
    total_tier1 = 0
    total_merged = 0

    for cpath in curation_files:
        rel_path = cpath.relative_to(root).as_posix()
        data = json.loads(cpath.read_text(encoding="utf-8"))
        doc_id = str(data.get("doc_id") or "").strip()
        seen_doc_ids.add(doc_id)

        if doc_id == "PROLOGUE":
            src_ids: List[str] = []
            for pre in ("PRE-01", "PRE-02", "PRE-03", "PRE-04"):
                src_ids.extend(fj_events.get(pre, []))
        else:
            src_ids = list(fj_events.get(doc_id, []))

        cur_ids, counts = extract_curated_event_ids(data)
        src_set = set(src_ids)
        cur_set = set(cur_ids)

        missing = sorted(src_set - cur_set)
        fabricated = sorted(cur_set - src_set)
        duplicates = sorted(k for k, cnt in Counter(cur_ids).items() if cnt > 1)

        schema_errors: List[str] = []
        steps = data.get("steps", [])
        if not steps:
            schema_errors.append("steps array is empty")
        for idx, st in enumerate(steps):
            if not st.get("step_id"):
                schema_errors.append(f"step[{idx}] missing step_id")
            if not st.get("date_badge"):
                schema_errors.append(f"step[{idx}] missing date_badge")
            if not st.get("spine_title"):
                schema_errors.append(f"step[{idx}] missing spine_title")
            if not isinstance(st.get("media"), dict):
                schema_errors.append(f"step[{idx}] missing media dict")

        coverage_pct = round(100.0 * len(src_set & cur_set) / len(src_set), 2) if src_set else 0.0
        passed = (
            bool(src_set)
            and not missing
            and not fabricated
            and not duplicates
            and not schema_errors
            and coverage_pct == 100.0
        )

        total_steps += counts["steps"]
        total_source_events += len(src_ids)
        total_tier3 += counts["tier3"]
        total_tier2 += counts["tier2"]
        total_tier1 += counts["tier1"]
        total_merged += counts["merged"]

        results.append(
            {
                "doc_id": doc_id,
                "file": rel_path,
                "steps": counts["steps"],
                "source_events": len(src_ids),
                "curated_unique_events": len(cur_set),
                "tier3": counts["tier3"],
                "tier2": counts["tier2"],
                "tier1": counts["tier1"],
                "merged": counts["merged"],
                "coverage_pct": coverage_pct,
                "missing_event_ids": missing,
                "fabricated_event_ids": fabricated,
                "duplicate_event_ids": duplicates,
                "schema_errors": schema_errors,
                "status": "PASS" if passed else "FAIL",
            }
        )

    missing_curation_docs = [d for d in expected_doc_ids if d not in seen_doc_ids]
    pass_docs = sum(1 for r in results if r["status"] == "PASS")
    fail_docs = len(results) - pass_docs
    all_pass = (fail_docs == 0) and (len(missing_curation_docs) == 0) and (len(results) == 122)

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    report = {
        "generated_at": now_iso,
        "all_pass": all_pass,
        "expected_curations": len(expected_doc_ids),
        "found_curations": len(results),
        "pass_curations": pass_docs,
        "fail_curations": fail_docs,
        "missing_curation_docs": missing_curation_docs,
        "summary": {
            "total_steps": total_steps,
            "total_source_events": total_source_events,
            "total_tier3": total_tier3,
            "total_tier2": total_tier2,
            "total_tier1": total_tier1,
            "total_merged": total_merged,
            "min_coverage_pct": min((r["coverage_pct"] for r in results), default=0.0),
            "total_missing_ids": sum(len(r["missing_event_ids"]) for r in results),
            "total_fabricated_ids": sum(len(r["fabricated_event_ids"]) for r in results),
            "total_duplicate_ids": sum(len(r["duplicate_event_ids"]) for r in results),
        },
        "results": results,
    }

    if write_report:
        reports_dir = root / "reports"
        reports_dir.mkdir(parents=True, exist_ok=True)
        (reports_dir / "curation_validation_report.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        s = report["summary"]
        md_lines = [
            f"# WW2_Archive 조사 A 타임라인 큐레이션 전수 교차 검증 리포트 ({now_iso})",
            "",
            "## 종합 요약",
            f"- **전체 판정:** `{'PASS' if all_pass else 'FAIL'}` (**{pass_docs}/{len(expected_doc_ids)}건 PASS**, 누락 문서 {len(missing_curation_docs)}건)",
            f"- **총 타임라인 스텝:** **{s['total_steps']:,}개**",
            f"- **원본 사건 100% 매칭:** 총 **{s['total_source_events']:,}건** (최저 커버리지 **{s['min_coverage_pct']}%** · 누락 **{s['total_missing_ids']}건** · 임의 생성 **{s['total_fabricated_ids']}건** · 중복 **{s['total_duplicate_ids']}건**)",
            f"- **중요도 분포:** ★★★(3성급) **{s['total_tier3']:,}건** · ★★(2성급) **{s['total_tier2']:,}건** · ★(1성급) **{s['total_tier1']:,}건** · 중복병합 **{s['total_merged']:,}건**",
            "",
            "## 파일별 검증표 (122건)",
            "| 문서 ID | 스텝 | 원본 사건 | 3성 | 2성 | 1성 | 병합 | 커버리지 | 누락 | 임의 | 중복 | 상태 |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
        for r in results:
            md_lines.append(
                f"| {r['doc_id']} | {r['steps']} | {r['source_events']} | {r['tier3']} | {r['tier2']} | {r['tier1']} | "
                f"{r['merged']} | {r['coverage_pct']}% | {len(r['missing_event_ids'])} | "
                f"{len(r['fabricated_event_ids'])} | {len(r['duplicate_event_ids'])} | **{r['status']}** |"
            )
        (reports_dir / "curation_validation_report.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    return report


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate all 122 Track A timeline curation JSONs")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    parser.add_argument("--no-report", action="store_true", help="Do not write reports/curation_validation_report.*")
    args = parser.parse_args(argv)

    rep = validate_all_curations(Path(args.repo_root), write_report=not args.no_report)
    s = rep["summary"]
    print(
        f"[Curation Validation {'PASS' if rep['all_pass'] else 'FAIL'}] "
        f"curations={rep['pass_curations']}/{rep['expected_curations']} | "
        f"steps={s['total_steps']} | events={s['total_source_events']:,} | "
        f"min_coverage={s['min_coverage_pct']}% | missing={s['total_missing_ids']} | "
        f"fabricated={s['total_fabricated_ids']} | dup={s['total_duplicate_ids']}"
    )
    if not rep["all_pass"]:
        if rep["missing_curation_docs"]:
            print(f"  Missing curations: {rep['missing_curation_docs']}", file=sys.stderr)
        for r in rep["results"]:
            if r["status"] != "PASS":
                print(
                    f"  FAIL {r['doc_id']} ({r['file']}): missing={r['missing_event_ids'][:5]} "
                    f"fabricated={r['fabricated_event_ids'][:5]} dup={r['duplicate_event_ids'][:5]} "
                    f"schema={r['schema_errors']}",
                    file=sys.stderr,
                )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
