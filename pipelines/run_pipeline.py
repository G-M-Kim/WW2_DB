#!/usr/bin/env python3
"""Unified CLI entrypoint for WW2_Archive (G-M-Kim/WW2_DB) ETL & Build Pipelines.

Stage 1 (Track B):
  python pipelines/run_pipeline.py --mode track-b --input _inputs/track_b_raw --control _inputs/control

Stage 2 (Track A + full integration without re-merging completed Track B):
  python pipelines/run_pipeline.py --mode track-a --input _inputs/full_drive_raw --control _inputs/control --skip-track-b
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Optional

# Ensure repo root is importable when invoked as `python pipelines/run_pipeline.py`
_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from pipelines.common.paths import REPO_ROOT, ensure_workspace_dirs
from pipelines.track_a.stage_a_pipeline import run_track_a_pipeline
from pipelines.track_b.stage1_preflight_zip import PreflightError, run_stage1_preflight
from pipelines.track_b.stage2_merge_track_b import MergeHardGateError, run_stage2_merge
from pipelines.track_b.stage3_extract_entities import ScaleScoreValidationError, run_stage3_extract
from pipelines.track_b.stage4_media_and_issues import run_stage4_media_and_issues
from pipelines.track_b.stage5_build_and_audit import run_stage5_build_and_audit


def run_track_b_full(
    input_dir: str | Path,
    control_dir: str | Path,
    repo_root: str | Path = REPO_ROOT,
    allow_partial: bool = False,
    strict_duplicates: bool = False,
    fetch_photos: bool = False,
    fetch_delay: float = 0.6,
    max_fetch: int = 0,
) -> dict:
    print("[Stage B1] Running Pre-flight validation...")
    s1 = run_stage1_preflight(
        input_dir=input_dir,
        control_dir=control_dir,
        repo_root=repo_root,
        allow_partial=allow_partial,
        strict_duplicates=strict_duplicates,
    )
    s1_sum = s1["report"]["summary"]
    print(
        f"  PASS: {s1_sum['matched_docs']}/{s1_sum['indexed_docs']} docs "
        f"({s1_sum['matched_parts']} parts, excluded_drive_dups={s1_sum['excluded_drive_duplicates_count']})"
    )

    print("[Stage B2] Running lossless .docx -> Markdown conversion & multi-part merge...")
    s2 = run_stage2_merge(
        matched_docs=s1["matched_docs"],
        control_dir=control_dir,
        repo_root=repo_root,
    )
    print(f"  PASS: merged {len(s2['audit_results'])} canonical documents (100.0% retention)")

    print("[Stage B3] Extracting category-group entities, place aliases, and validating scale_score...")
    s3 = run_stage3_extract(
        merged_outputs=s2["merged_outputs"],
        repo_root=repo_root,
    )
    print(
        f"  PASS: {s3['entities_index']['total_entities']:,} entities | "
        f"{s3['place_aliases']['total_entries']:,} historical<->modern place aliases | 0 scale_score errors"
    )

    print("[Stage B4] Generating media manifest and Track B pending issue tickets...")
    s4 = run_stage4_media_and_issues(
        full_jsons=s3["full_jsons"],
        entities_index=s3["entities_index"],
        manifest_entries=s2["manifest_entries"],
        master_issues_map=s2["master_issues_map"],
        sync_meta=s2["sync_meta"],
        repo_root=repo_root,
        fetch_photos=fetch_photos,
        fetch_delay=fetch_delay,
        max_fetch=max_fetch,
    )
    print(
        f"  PASS: {s4['entity_photos_count']:,} photo entries "
        f"(verified locked: {s4['verified_photos_preserved']}) | "
        f"{s4['pending_tickets_count']:,} pending tickets"
    )

    print("[Stage B5] Building dist_data/wiki_search_index.json, state snapshots, and audit report...")
    s5 = run_stage5_build_and_audit(
        full_jsons=s3["full_jsons"],
        entities_index=s3["entities_index"],
        place_aliases=s3["place_aliases"],
        audit_results=s2["audit_results"],
        stage4_stats=s4,
        sync_meta=s2["sync_meta"],
        control_dir=control_dir,
        repo_root=repo_root,
    )
    print(
        f"  PASS: wiki_search_index built ({s5['wiki_stats']['total_docs']} docs, "
        f"{s5['wiki_stats']['total_entities']:,} entities, {s5['wiki_stats']['total_place_aliases']:,} place aliases)"
    )

    return {"stage1": s1, "stage2": s2, "stage3": s3, "stage4": s4, "stage5": s5}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="WW2_Archive unified deterministic ETL & Wiki/Timeline build pipeline"
    )
    parser.add_argument(
        "--mode",
        choices=["track-b", "track-a", "all"],
        required=True,
        help="Pipeline mode: track-b (Stage 1), track-a (Stage 2), or all",
    )
    parser.add_argument(
        "--input",
        default="_inputs/track_b_raw",
        help="Input directory containing raw .docx files",
    )
    parser.add_argument(
        "--control",
        default="_inputs/control",
        help="Control directory containing active + archive MASTER_CONTROL .xlsx files",
    )
    parser.add_argument(
        "--repo-root",
        default=str(REPO_ROOT),
        help="Target repository root directory",
    )
    parser.add_argument(
        "--skip-track-b",
        action="store_true",
        help="Skip Track B document merging during Stage 2 (track-a / all) runs",
    )
    parser.add_argument(
        "--allow-partial",
        action="store_true",
        help="Skip missing/incomplete documents during Stage B1 pre-flight instead of aborting",
    )
    parser.add_argument(
        "--strict-duplicates",
        action="store_true",
        help="Fail Stage B1 even on Google Drive (1)/_DUPLICATE_UNUSED_ export artifacts",
    )
    parser.add_argument(
        "--fetch-photos",
        action="store_true",
        help="Query Wikimedia Commons API for unverified media entries in Stage B4",
    )
    parser.add_argument(
        "--fetch-delay",
        type=float,
        default=0.6,
        help="Delay in seconds between Wikimedia Commons API requests",
    )
    parser.add_argument(
        "--max-fetch",
        type=int,
        default=0,
        help="Optional cap on Wikimedia API lookups (0 = unlimited)",
    )
    parser.add_argument(
        "--filter",
        default="",
        help="Optional comma-separated filter keyword for Track A (e.g. '1936' or '1936-01,1936-02')",
    )
    args = parser.parse_args(argv)

    root = Path(args.repo_root).resolve()
    ensure_workspace_dirs(root)

    try:
        if args.mode in ("track-b", "all") and not args.skip_track_b:
            run_track_b_full(
                input_dir=args.input,
                control_dir=args.control,
                repo_root=root,
                allow_partial=args.allow_partial,
                strict_duplicates=args.strict_duplicates,
                fetch_photos=args.fetch_photos,
                fetch_delay=args.fetch_delay,
                max_fetch=args.max_fetch,
            )
        elif args.skip_track_b:
            print("[Info] --skip-track-b active: preserving existing Track B canonical docs & data.")

        if args.mode in ("track-a", "all"):
            print("[Track A] Running Track A timeline pipeline & bidirectional backlinks...")
            ta_res = run_track_a_pipeline(
                input_dir=args.input,
                control_dir=args.control,
                repo_root=root,
                filter_keyword=args.filter,
                skip_track_b=args.skip_track_b,
            )
            print(
                f"  Track A complete: docs={ta_res['audit']['docs_processed']} | "
                f"all_pass={ta_res['audit']['all_pass']} | "
                f"backlinks(B->B={ta_res['backlinks']['stats']['track_b_docs_with_cross_refs']}, "
                f"A->B={ta_res['backlinks']['stats']['track_a_events_with_b_refs']})"
            )
    except (PreflightError, MergeHardGateError, ScaleScoreValidationError) as exc:
        print(f"\n[HARD GATE FAILED] {exc}", file=sys.stderr)
        return 1

    print("\n[SUCCESS] WW2_Archive pipeline completed all stages cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
