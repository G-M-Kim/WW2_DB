"""Post-research supplement override layer (content/supplements/{track_a,track_b}/).

Canonical documents in content/track_b_countries/ and content/track_a_timeline/ are NEVER
overwritten by AI. Completed deep-research verifications are stored as:
  content/supplements/{track_a,track_b}/{ID}_verified.md
and automatically merged at build time (Stage B5 / Stage A build) into dist_data/ and web/.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

from .markdown_utils import parse_yaml_frontmatter, sha256_short


def load_supplements(supplements_dir: str | Path) -> Dict[str, List[Dict[str, Any]]]:
    """Load all *_verified.md files indexed by target_doc (and doc_id/github_path)."""
    sdir = Path(supplements_dir)
    by_target: Dict[str, List[Dict[str, Any]]] = {}
    if not sdir.exists():
        return by_target

    for md_path in sorted(sdir.glob("*_verified.md")):
        raw = md_path.read_text(encoding="utf-8")
        meta, body = parse_yaml_frontmatter(raw)
        issue_id = str(meta.get("issue_id") or md_path.stem.replace("_verified", "")).strip()
        target_doc = str(meta.get("target_doc") or meta.get("doc_id") or "").strip()
        target_path = str(meta.get("github_path") or "").strip()

        record = {
            "supplement_file": md_path.name,
            "issue_id": issue_id,
            "target_doc": target_doc,
            "github_path": target_path,
            "verified_at": str(meta.get("verified_at") or ""),
            "title": str(meta.get("title") or issue_id),
            "sources": meta.get("sources") or [],
            "body_markdown": body.strip(),
            "sha256": sha256_short(raw),
        }

        keys = [k for k in (target_doc, target_path) if k]
        if not keys:
            keys = ["_unassigned"]
        for k in keys:
            by_target.setdefault(k, []).append(record)

    return by_target


def find_supplements_for_doc(
    supplements_map: Dict[str, List[Dict[str, Any]]],
    doc_id: str,
    github_path: str = "",
) -> List[Dict[str, Any]]:
    """Return deduplicated list of verified supplements targeting a given document."""
    seen = set()
    matched: List[Dict[str, Any]] = []
    for key in (doc_id, github_path):
        if not key:
            continue
        for item in supplements_map.get(key, []):
            fname = item["supplement_file"]
            if fname not in seen:
                seen.add(fname)
                matched.append(item)
    return matched
