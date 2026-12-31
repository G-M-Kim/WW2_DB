#!/usr/bin/env python3
"""Build bidirectional Track A <-> Track B & Track B <-> Track B backlinks (dist_data/backlinks.json).

Scans:
- All 125 Track A full_json documents (events + narrative_sections) for [참조: ...] and CC_NN-slug codes
- All 163 Track B canonical + extension Markdown documents for exact doc resolution and b_to_b links

Produces dist_data/backlinks.json with:
- a_to_b: {event_id: [{doc_id, doc_slug, github_path, title, country_name, category_name, wiki_url}]}
- b_to_a: {track_b_doc_id: [{track_a_doc, period_key, event_id, date, title, anchor, timeline_url}]}
- b_to_b: {track_b_rel_path: [referenced_doc_id, ...]}
- stats: aggregate linkage counts
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from pipelines.common.markdown_utils import PIPELINE_VERSION, parse_yaml_frontmatter
from pipelines.common.paths import COUNTRY_CODE_TO_SLUG, REPO_ROOT

# Matches any CC_NN-slug reference (inside [참조: ...] or standalone in prose)
TRACK_B_CODE_RE = re.compile(
    r"\b(DE|FR|GB|US|JP|IT|SU|OT)_(\d{2})[-_]([a-z0-9][a-z0-9\-]*)\b",
    re.IGNORECASE,
)

COUNTRY_NAME_KO = {
    "DE": "독일",
    "FR": "프랑스",
    "GB": "영국",
    "US": "미국",
    "JP": "일본",
    "IT": "이탈리아",
    "SU": "소련",
    "OT": "기타 주요국",
}


def load_track_b_catalog(repo_root: Path) -> Tuple[Dict[str, Dict[str, str]], Dict[Tuple[str, str], Dict[str, str]]]:
    """Load exact doc_id and (country_code, category_no) fallback maps for all Track B wiki documents."""
    by_doc_id: Dict[str, Dict[str, str]] = {}
    by_cc_cat: Dict[Tuple[str, str], Dict[str, str]] = {}

    # 1) Prefer metadata from dist_data/wiki_search_index.json if available
    idx_path = repo_root / "dist_data" / "wiki_search_index.json"
    if idx_path.exists():
        idx_data = json.loads(idx_path.read_text(encoding="utf-8"))
        for d in idx_data.get("documents", []):
            doc_id = str(d.get("doc_id") or "").strip()
            gh_path = str(d.get("github_path") or "").strip()
            if not doc_id or not gh_path:
                continue
            doc_slug = gh_path[:-3] if gh_path.endswith(".md") else gh_path
            cc = str(d.get("country_code") or "").upper()
            cat_no = str(d.get("category_no") or "").zfill(2)
            rec = {
                "doc_id": doc_id,
                "doc_slug": doc_slug,
                "github_path": gh_path,
                "title": str(d.get("title") or doc_id),
                "country_code": cc,
                "country_name": str(d.get("country_name") or COUNTRY_NAME_KO.get(cc, cc)),
                "category_no": cat_no,
                "category_name": str(d.get("category_name") or ""),
                "wiki_url": f"../index.html?doc={doc_slug}",
            }
            by_doc_id[doc_id.upper()] = rec
            if cc and cat_no:
                by_cc_cat[(cc, cat_no)] = rec

    # 2) Also scan content/track_b_countries/ directly for any docs not yet indexed
    tb_dir = repo_root / "content" / "track_b_countries"
    if tb_dir.exists():
        slug_to_cc = {v: k for k, v in COUNTRY_CODE_TO_SLUG.items()}
        slug_to_cc["other-countries"] = "OT"
        for md_path in sorted(tb_dir.rglob("*.md")):
            rel = md_path.relative_to(tb_dir).as_posix()
            if rel == "espionage-overview.md":
                continue
            c_slug = md_path.parent.name
            cc = slug_to_cc.get(c_slug, "")
            m_cat = re.match(r"^(\d{2})-(.+)\.md$", md_path.name)
            if not cc or not m_cat:
                continue
            cat_no = m_cat.group(1)
            doc_id = f"{cc}_{md_path.stem}"
            if doc_id.upper() in by_doc_id:
                continue
            meta, _ = parse_yaml_frontmatter(md_path.read_text(encoding="utf-8"))
            doc_slug = rel[:-3]
            rec = {
                "doc_id": str(meta.get("doc_id") or doc_id),
                "doc_slug": doc_slug,
                "github_path": rel,
                "title": str(meta.get("title") or doc_id),
                "country_code": cc,
                "country_name": COUNTRY_NAME_KO.get(cc, cc),
                "category_no": cat_no,
                "category_name": str(meta.get("category_name") or ""),
                "wiki_url": f"../index.html?doc={doc_slug}",
            }
            by_doc_id[rec["doc_id"].upper()] = rec
            by_cc_cat[(cc, cat_no)] = rec

    return by_doc_id, by_cc_cat


def resolve_track_b_ref(
    cc: str,
    cat_no: str,
    slug_tail: str,
    by_doc_id: Dict[str, Dict[str, str]],
    by_cc_cat: Dict[Tuple[str, str], Dict[str, str]],
) -> Optional[Dict[str, str]]:
    """Resolve CC_NN-slug to canonical Track B wiki metadata (exact match or (CC, NN) fallback)."""
    cc_u = cc.upper()
    cat_z = cat_no.zfill(2)
    candidate_key = f"{cc_u}_{cat_z}-{slug_tail.lower()}"
    if candidate_key.upper() in by_doc_id:
        return by_doc_id[candidate_key.upper()]
    return by_cc_cat.get((cc_u, cat_z))


def _period_key_for_doc(doc_id: str) -> str:
    if doc_id.startswith("PRE-"):
        return "PROLOGUE"
    if doc_id.startswith("POST-"):
        return "EPILOGUE"
    return doc_id


def _extract_refs_from_text(
    text: str,
    by_doc_id: Dict[str, Dict[str, str]],
    by_cc_cat: Dict[Tuple[str, str], Dict[str, str]],
) -> List[Dict[str, str]]:
    found: List[Dict[str, str]] = []
    seen: Set[str] = set()
    for m in TRACK_B_CODE_RE.finditer(text or ""):
        resolved = resolve_track_b_ref(m.group(1), m.group(2), m.group(3), by_doc_id, by_cc_cat)
        if resolved and resolved["doc_id"] not in seen:
            seen.add(resolved["doc_id"])
            found.append(resolved)
    return found


def build_all_backlinks(repo_root: Path = REPO_ROOT, write_output: bool = True) -> Dict[str, Any]:
    root = Path(repo_root).resolve()
    by_doc_id, by_cc_cat = load_track_b_catalog(root)

    a_to_b: Dict[str, List[Dict[str, str]]] = {}
    b_to_a: Dict[str, List[Dict[str, str]]] = defaultdict(list)
    seen_b_to_a: Set[Tuple[str, str]] = set()
    total_a_to_b_links = 0

    fj_root = root / "data" / "track_a" / "full_json"
    if fj_root.exists():
        for jpath in sorted(fj_root.rglob("*.json")):
            data = json.loads(jpath.read_text(encoding="utf-8"))
            doc_id = str(data.get("meta", {}).get("doc_id") or jpath.stem)
            period_key = _period_key_for_doc(doc_id)

            # 1) Monthly events
            for per in data.get("periods", []):
                for cat in per.get("categories", []):
                    for ev in cat.get("events", []):
                        ev_id = str(ev.get("event_id") or "").strip()
                        if not ev_id:
                            continue
                        blob_parts = [
                            " ".join(ev.get("track_b_refs") or []),
                            ev.get("title", ""),
                            ev.get("date_region", ""),
                            ev.get("background", ""),
                            ev.get("development", ""),
                            ev.get("result", ""),
                            ev.get("actors", ""),
                            ev.get("military_details", ""),
                            "\n".join(ev.get("extra_lines") or []),
                        ]
                        refs = _extract_refs_from_text("\n".join(blob_parts), by_doc_id, by_cc_cat)
                        if not refs:
                            continue

                        a_to_b[ev_id] = [
                            {
                                "doc_id": r["doc_id"],
                                "doc_slug": r["doc_slug"],
                                "github_path": r["github_path"],
                                "title": r["title"],
                                "country_name": r["country_name"],
                                "category_name": r["category_name"],
                                "wiki_url": r["wiki_url"],
                            }
                            for r in refs
                        ]
                        total_a_to_b_links += len(refs)
                        date_str = str(ev.get("start_date") or doc_id)
                        title_str = str(ev.get("title") or ev_id)
                        anchor_str = str(ev.get("anchor") or "")
                        tl_url = f"./timeline/index.html?period={period_key}&event={ev_id}"
                        for r in refs:
                            pair = (r["doc_id"], ev_id)
                            if pair not in seen_b_to_a:
                                seen_b_to_a.add(pair)
                                b_to_a[r["doc_id"]].append(
                                    {
                                        "track_a_doc": doc_id,
                                        "period_key": period_key,
                                        "event_id": ev_id,
                                        "date": date_str,
                                        "title": title_str,
                                        "anchor": anchor_str,
                                        "timeline_url": tl_url,
                                    }
                                )

            # 2) Narrative sections (PRE-01..04, POST-01)
            for sec in data.get("narrative_sections", []):
                ev_id = str(sec.get("event_id") or "").strip()
                if not ev_id:
                    continue
                blob = sec.get("heading", "") + "\n" + "\n".join(sec.get("lines") or [])
                refs = _extract_refs_from_text(blob, by_doc_id, by_cc_cat)
                if not refs:
                    continue
                a_to_b[ev_id] = [
                    {
                        "doc_id": r["doc_id"],
                        "doc_slug": r["doc_slug"],
                        "github_path": r["github_path"],
                        "title": r["title"],
                        "country_name": r["country_name"],
                        "category_name": r["category_name"],
                        "wiki_url": r["wiki_url"],
                    }
                    for r in refs
                ]
                total_a_to_b_links += len(refs)
                tl_url = f"./timeline/index.html?period={period_key}&event={ev_id}"
                for r in refs:
                    pair = (r["doc_id"], ev_id)
                    if pair not in seen_b_to_a:
                        seen_b_to_a.add(pair)
                        b_to_a[r["doc_id"]].append(
                            {
                                "track_a_doc": doc_id,
                                "period_key": period_key,
                                "event_id": ev_id,
                                "date": str(sec.get("date") or doc_id),
                                "title": str(sec.get("heading") or ev_id),
                                "anchor": str(sec.get("anchor") or ""),
                                "timeline_url": tl_url,
                            }
                        )

    # Sort each Track B doc's backlinks chronologically
    for k in list(b_to_a.keys()):
        b_to_a[k].sort(key=lambda x: (x.get("date") or "", x.get("event_id") or ""))

    # 3) Track B <-> Track B cross-references
    b_to_b: Dict[str, List[str]] = {}
    tb_dir = root / "content" / "track_b_countries"
    if tb_dir.exists():
        for md_path in sorted(tb_dir.rglob("*.md")):
            rel = md_path.relative_to(tb_dir).as_posix()
            text = md_path.read_text(encoding="utf-8")
            refs = _extract_refs_from_text(text, by_doc_id, by_cc_cat)
            doc_ids = sorted({r["doc_id"] for r in refs if r["github_path"] != rel})
            if doc_ids:
                b_to_b[rel] = doc_ids

    payload = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pipeline_version": PIPELINE_VERSION,
        "a_to_b": a_to_b,
        "b_to_a": dict(sorted(b_to_a.items())),
        "b_to_b": b_to_b,
        "stats": {
            "track_a_events_with_b_refs": len(a_to_b),
            "total_a_to_b_links": total_a_to_b_links,
            "track_b_docs_referenced_by_a": len(b_to_a),
            "track_b_docs_with_cross_refs": len(b_to_b),
        },
    }

    if write_output:
        out_path = root / "dist_data" / "backlinks.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    return payload


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Build bidirectional Track A <-> Track B backlinks")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    args = parser.parse_args(argv)

    res = build_all_backlinks(Path(args.repo_root), write_output=True)
    st = res["stats"]
    print(
        f"[Backlinks PASS] track_a_events_linked={st['track_a_events_with_b_refs']:,} | "
        f"total_a_to_b_links={st['total_a_to_b_links']:,} | "
        f"track_b_docs_linked={st['track_b_docs_referenced_by_a']} | "
        f"track_b_cross_refs={st['track_b_docs_with_cross_refs']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
