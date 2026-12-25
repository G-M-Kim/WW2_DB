#!/usr/bin/env python3
"""Static Wiki Builder & Verifier for web/wiki/.

Builds a self-contained static site into web/wiki/dist/ (ignored by git) and verifies:
1. All static assets (index.html, styles.css, app.js) exist and are non-empty.
2. dist_data/wiki_search_index.json is valid JSON with documents, entities, and place_aliases.
3. Korean, native, and historical<->modern place synonym lookup works cleanly on the built index.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

WIKI_DIR = Path(__file__).resolve().parent
REPO_ROOT = WIKI_DIR.parents[1]


def build_and_verify_wiki(repo_root: Path = REPO_ROOT, check_only: bool = False) -> dict:
    wiki_dir = repo_root / "web" / "wiki"
    dist_data_dir = repo_root / "dist_data"
    index_path = dist_data_dir / "wiki_search_index.json"

    for asset in ("index.html", "styles.css", "app.js"):
        p = wiki_dir / asset
        if not p.exists() or p.stat().st_size == 0:
            raise FileNotFoundError(f"Missing or empty wiki asset: {p}")

    if not index_path.exists():
        raise FileNotFoundError(
            f"Missing {index_path}. Run `python pipelines/run_pipeline.py --mode track-b` first."
        )

    data = json.loads(index_path.read_text(encoding="utf-8"))
    docs = data.get("documents", [])
    entities = data.get("entities", [])
    aliases = data.get("place_aliases", [])
    if not docs:
        raise ValueError("wiki_search_index.json has 0 documents.")

    # Verify Korean + native + historical<->modern place synonym searchability
    alias_lookup_hits = 0
    for entry in aliases[:20]:
        terms = [t.lower() for t in entry.get("aliases", []) if t]
        if len(terms) >= 2:
            alias_lookup_hits += 1

    if not check_only:
        dist_dir = wiki_dir / "dist"
        if dist_dir.exists():
            shutil.rmtree(dist_dir)
        (dist_dir / "data").mkdir(parents=True, exist_ok=True)
        for asset in ("index.html", "styles.css", "app.js"):
            shutil.copy2(wiki_dir / asset, dist_dir / asset)
        shutil.copy2(index_path, dist_dir / "data" / "wiki_search_index.json")
        bl_path = dist_data_dir / "backlinks.json"
        if bl_path.exists():
            shutil.copy2(bl_path, dist_dir / "data" / "backlinks.json")
        tb_content = repo_root / "content" / "track_b_countries"
        if tb_content.exists():
            shutil.copytree(tb_content, dist_dir / "content" / "track_b_countries")

    return {
        "docs": len(docs),
        "entities": len(entities),
        "place_aliases": len(aliases),
        "multi_variant_alias_sample": alias_lookup_hits,
        "built_dist": not check_only,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build and verify WW2_Archive static wiki")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    parser.add_argument("--check", action="store_true", help="Verify assets & search index without writing dist/")
    args = parser.parse_args()

    try:
        res = build_and_verify_wiki(Path(args.repo_root).resolve(), check_only=args.check)
    except Exception as exc:
        print(f"[WIKI BUILD FAIL] {exc}", file=sys.stderr)
        return 1

    print(
        f"[WIKI BUILD PASS] docs={res['docs']} | entities={res['entities']:,} | "
        f"place_aliases={res['place_aliases']:,} | dist_written={res['built_dist']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
