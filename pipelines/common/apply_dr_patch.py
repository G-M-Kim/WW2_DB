#!/usr/bin/env python3
"""Stage 5 Deep Research Patch Applicator (`patches/incoming/` -> `content/supplements/` + `patches/applied/`).

Strictly obeys AGENTS.md Section 1 & Section 5:
- NEVER modifies canonical `content/track_a_timeline/` or `content/track_b_countries/` Markdown files.
- Parses structured `### [ISS-xxx] 최종 검증 패치` / `### [ISSUE-xxx] 최종 검증 패치` blocks from
  completed Google Deep Research reports saved in `patches/incoming/{Brief_ID}.md`.
- Writes verified override supplements to `content/supplements/{track_a,track_b}/{ISSUE-ID}_verified.md`.
- Updates `issues/master_issues_all.json` statuses (`resolved` / `deferred`) and moves processed
  reports to `patches/applied/{Brief_ID}.md`.
- Re-runs `generate_dr_briefs()` to refresh `tools/brief_launcher.html` and remaining counts.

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
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from pipelines.common.generate_dr_briefs import generate_dr_briefs, resolve_issue_target_doc
from pipelines.common.paths import REPO_ROOT

PATCH_HEADER_RE = re.compile(
    r"^#{2,4}\s+\[?((?:ISS|ISSUE)-\d+)\]?\s*최종\s*검증\s*패치",
    re.MULTILINE | re.IGNORECASE,
)
VERDICT_RE = re.compile(
    r"판정\s*:?\s*\*{0,2}\s*`?(resolved|in_progress|deferred)`?",
    re.IGNORECASE,
)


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

        # Extract any cited URLs / identifiers from source table lines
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
                "body_markdown": body,
                "source_rows_count": len(source_rows),
            }
        )
    return blocks


def apply_incoming_patches(
    repo_root: Path = REPO_ROOT,
    single_file: Optional[Path] = None,
    dry_run: bool = False,
    refresh_briefs: bool = True,
) -> Dict[str, Any]:
    root = Path(repo_root).resolve()
    incoming_dir = root / "patches" / "incoming"
    applied_dir = root / "patches" / "applied"
    master_path = root / "issues" / "master_issues_all.json"

    incoming_dir.mkdir(parents=True, exist_ok=True)
    applied_dir.mkdir(parents=True, exist_ok=True)

    if not master_path.exists():
        raise FileNotFoundError(f"Missing {master_path}")

    master_data = json.loads(master_path.read_text(encoding="utf-8"))
    issues_by_id = {str(it["issue_id"]).upper(): it for it in master_data.get("issues", [])}

    if single_file is not None:
        files = [Path(single_file).resolve()]
    else:
        files = sorted(p for p in incoming_dir.glob("*.md") if p.is_file())

    now_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    summary: Dict[str, Any] = {
        "dry_run": dry_run,
        "files_scanned": len(files),
        "files_applied": 0,
        "patches_resolved": 0,
        "patches_in_progress": 0,
        "patches_deferred": 0,
        "supplements_written": [],
        "warnings": [],
    }

    for fpath in files:
        text = fpath.read_text(encoding="utf-8")
        brief_id = fpath.stem.upper()
        blocks = parse_patch_blocks(text)
        if not blocks:
            summary["warnings"].append(f"{fpath.name}: no `### [ISS/ISSUE-xxx] 최종 검증 패치` blocks found; skipped.")
            continue

        file_had_valid_block = False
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

            if verdict == "resolved":
                summary["patches_resolved"] += 1
                supp_rel = f"content/supplements/{track_sub}/{iid}_verified.md"
                supp_path = root / supp_rel
                supp_md = (
                    "---\n"
                    f'issue_id: "{iid}"\n'
                    f'brief_id: "{brief_id}"\n'
                    f'target_doc: "{target["doc_id"]}"\n'
                    f'github_path: "{target["doc_path"].replace("content/track_b_countries/", "").replace("content/track_a_timeline/", "")}"\n'
                    f'verdict: "resolved"\n'
                    f'verified_at: "{now_date}"\n'
                    "---\n\n"
                    f"## [{iid}] 딥리서치 1차 검증 보충 사료 ({brief_id})\n\n"
                    f"{blk['body_markdown']}\n"
                )
                summary["supplements_written"].append(supp_rel)
                if not dry_run:
                    supp_path.parent.mkdir(parents=True, exist_ok=True)
                    supp_path.write_text(supp_md, encoding="utf-8")
                    iss["status"] = "resolved"
                    iss["raw_status"] = "해결"
                    iss["resolved_date"] = now_date
            elif verdict == "deferred":
                summary["patches_deferred"] += 1
                if not dry_run:
                    iss["status"] = "hold"
                    iss["raw_status"] = "보류(오프라인 사료 필요)"
            else:
                summary["patches_in_progress"] += 1

        if file_had_valid_block:
            summary["files_applied"] += 1
            if not dry_run:
                shutil.move(str(fpath), str(applied_dir / fpath.name))

    if not dry_run and summary["files_applied"] > 0:
        # Refresh summary counts in master_issues_all.json
        st_counts = {"open": 0, "hold": 0, "resolved": 0}
        for it in master_data.get("issues", []):
            s = str(it.get("status") or "open")
            st_counts[s] = st_counts.get(s, 0) + 1
        master_data["generated_at"] = now_iso
        if isinstance(master_data.get("issues_summary"), dict):
            master_data["issues_summary"]["status_counts"] = st_counts
        master_path.write_text(json.dumps(master_data, ensure_ascii=False, indent=2), encoding="utf-8")

        if refresh_briefs:
            generate_dr_briefs(root)

    return summary


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Apply Stage 4 Deep Research patch reports from patches/incoming/")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    parser.add_argument("--file", default=None, help="Apply a single patch file instead of all patches/incoming/*.md")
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
    for w in res["warnings"]:
        print(f"  [WARN] {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
