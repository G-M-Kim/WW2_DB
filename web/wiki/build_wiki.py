#!/usr/bin/env python3
"""Static Wiki Builder & Integrity Verifier for WW2_Archive (GitHub Pages subpath-safe).

Zero Node.js/npm dependencies — standalone Python build script producing `web/wiki/dist/`:
- `.nojekyll` (prevents GitHub Pages Jekyll filtering)
- `index.html`, `styles.css`, `app.js`, `vendor/marked.min.js`
- `timeline/index.html` (Stage 2 interactive timeline placeholder)
- `data/wiki_search_index.json` (lightweight metadata/entity/alias search index — NO full .md bodies)
- `data/entity_photos.json` (converted from media/entity_photos.yaml: verified + auto_fetched photos)
- `data/supplements.json` (loaded from content/supplements/track_b/*_verified.md)
- `data/backlinks.json` (Track A <-> Track B & Track B <-> Track B cross-reference graph)
- `content/track_b_countries/{country}/{NN-slug}.md` (154 canonical docs for lazy fetch())

Usage:
  python web/wiki/build_wiki.py
  python web/wiki/build_wiki.py --check
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import yaml

WIKI_DIR = Path(__file__).resolve().parent
REPO_ROOT = WIKI_DIR.parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from pipelines.common.supplements import load_supplements

REQUIRED_SOURCE_ASSETS = (
    "index.html",
    "styles.css",
    "app.js",
    "vendor/marked.min.js",
)


def _convert_entity_photos_yaml(yaml_path: Path) -> Dict[str, Any]:
    """Convert media/entity_photos.yaml into a compact JSON lookup for the wiki UI."""
    status_counts: Counter[str] = Counter()
    by_doc: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    by_entity: Dict[str, Dict[str, Any]] = {}

    if yaml_path.exists():
        raw = yaml.safe_load(yaml_path.read_text(encoding="utf-8")) or {}
        if isinstance(raw, dict):
            for eid, rec in sorted(raw.items()):
                if not isinstance(rec, dict):
                    continue
                st = str(rec.get("status") or "pending_fetch").strip().lower()
                status_counts[st] += 1
                img_url = rec.get("image_url")
                if st in ("verified", "auto_fetched") and img_url:
                    compact = {
                        "entity_id": str(eid),
                        "entity_type": rec.get("entity_type", ""),
                        "doc_id": rec.get("doc_id", ""),
                        "country_slug": rec.get("country_slug", ""),
                        "category_no": str(rec.get("category_no", "")),
                        "anchor_id": rec.get("anchor_id", ""),
                        "name": rec.get("name", ""),
                        "native_name": rec.get("native_name", ""),
                        "status": st,
                        "image_url": img_url,
                        "source_page_url": rec.get("source_page_url") or "",
                        "archive_id": rec.get("wikimedia_archive_id") or rec.get("archive_id") or "",
                        "credit": rec.get("credit") or "Wikimedia Commons",
                        "license": rec.get("license") or "Public Domain / CC",
                        "caption": rec.get("caption") or rec.get("name") or "",
                    }
                    by_entity[str(eid)] = compact
                    doc_id = compact["doc_id"]
                    if doc_id:
                        by_doc[doc_id].append(compact)

    # Sort each doc's gallery so `verified` photos always appear before `auto_fetched`
    for doc_id, items in by_doc.items():
        items.sort(key=lambda x: (0 if x["status"] == "verified" else 1, x["entity_id"]))

    return {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "summary": {
            "total_entries": sum(status_counts.values()),
            "verified": status_counts.get("verified", 0),
            "auto_fetched": status_counts.get("auto_fetched", 0),
            "pending_fetch": status_counts.get("pending_fetch", 0),
            "docs_with_photos": len(by_doc),
        },
        "by_doc": dict(by_doc),
        "by_entity": by_entity,
    }


def _build_supplements_json(supplements_dir: Path) -> Dict[str, Any]:
    """Load verified deep-research supplements from content/supplements/track_b/."""
    loaded = load_supplements(supplements_dir)
    unique_files = set()
    for items in loaded.values():
        for it in items:
            unique_files.add(it["supplement_file"])
    return {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_supplements": len(unique_files),
        "by_target": loaded,
    }


def _check_relative_paths(wiki_dir: Path) -> List[str]:
    """Ensure index.html and app.js use relative paths (./...) for GitHub Pages subpath safety."""
    errors: List[str] = []
    html_text = (wiki_dir / "index.html").read_text(encoding="utf-8")
    for m in re.finditer(r'(?:src|href)=["\'](/[^"\']+)["\']', html_text):
        errors.append(f"Absolute root path in index.html breaks GitHub Pages subpath: {m.group(1)}")
    js_text = (wiki_dir / "app.js").read_text(encoding="utf-8")
    for m in re.finditer(r'fetch\(\s*["\'](/[^"\']+)["\']', js_text):
        errors.append(f"Absolute root fetch() in app.js breaks GitHub Pages subpath: {m.group(1)}")
    return errors


def _render_dist_timeline_placeholder() -> str:
    return """<!DOCTYPE html>
<html lang="ko" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>WW2_Archive — 인터랙티브 타임라인 (조사 A · 2단계 예정)</title>
  <link rel="stylesheet" href="../styles.css" />
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand-group">
        <a href="../index.html" class="brand-link">
          <span class="brand-title">WW2_Archive</span>
          <span class="brand-badge">TIMELINE</span>
        </a>
      </div>
      <nav class="top-nav">
        <a href="../index.html" class="nav-pill">위키 (Track B)</a>
        <a href="./index.html" class="nav-pill active">인터랙티브 타임라인</a>
      </nav>
    </div>
  </header>
  <main style="max-width:860px;margin:3rem auto;padding:0 1.25rem;">
    <section class="welcome-card">
      <h1>인터랙티브 타임라인 (조사 A 완료 후 연결 예정)</h1>
      <p>
        현재 1단계(조사 B: 7개국 × 22카테고리 = 154개 정본 백과사전 위키)가 가동 중입니다.
        추후 조사 A(1936~1945 월별 연표) 전체 ZIP 투입 시
        <code>python pipelines/run_pipeline.py --mode track-a --skip-track-b</code> 명령으로
        <code>timeline_steps.json</code>과 조사 A↔B 양방향 역링크(<code>backlinks.json</code>)가 자동 연결됩니다.
      </p>
      <p><a href="../index.html" class="action-btn">← 위키로 돌아가기</a></p>
    </section>
  </main>
</body>
</html>
"""


def build_and_verify_wiki(repo_root: Path = REPO_ROOT, check_only: bool = False) -> Dict[str, Any]:
    wiki_dir = repo_root / "web" / "wiki"
    dist_data_dir = repo_root / "dist_data"
    index_path = dist_data_dir / "wiki_search_index.json"
    tb_content = repo_root / "content" / "track_b_countries"
    photos_yaml = repo_root / "media" / "entity_photos.yaml"
    supplements_dir = repo_root / "content" / "supplements" / "track_b"
    backlinks_src = dist_data_dir / "backlinks.json"

    # 1. Verify required source assets
    for rel_asset in REQUIRED_SOURCE_ASSETS:
        p = wiki_dir / rel_asset
        if not p.exists() or p.stat().st_size == 0:
            raise FileNotFoundError(f"Missing or empty required wiki asset: {p}")

    # 2. Verify subpath-safe relative URLs
    rel_errors = _check_relative_paths(wiki_dir)
    if rel_errors:
        raise ValueError("; ".join(rel_errors))

    # 3. Verify lightweight search index & 154 canonical Markdown files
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

    missing_mds: List[str] = []
    for d in docs:
        gh_path = d.get("github_path", "")
        if not gh_path or not (tb_content / gh_path).exists():
            missing_mds.append(gh_path or str(d.get("doc_id")))
    if missing_mds:
        raise FileNotFoundError(
            f"Missing {len(missing_mds)} canonical Markdown file(s) referenced by index: {missing_mds[:10]}"
        )

    # 4. Convert entity_photos.yaml & load supplements override layer
    photos_payload = _convert_entity_photos_yaml(photos_yaml)
    supplements_payload = _build_supplements_json(supplements_dir)
    backlinks_payload = (
        json.loads(backlinks_src.read_text(encoding="utf-8"))
        if backlinks_src.exists()
        else {"a_to_b": {}, "b_to_a": {}, "b_to_b": {}, "stats": {}}
    )

    dist_dir = wiki_dir / "dist"
    if not check_only:
        if dist_dir.exists():
            shutil.rmtree(dist_dir)
        (dist_dir / "data").mkdir(parents=True, exist_ok=True)
        (dist_dir / "vendor").mkdir(parents=True, exist_ok=True)
        (dist_dir / "timeline").mkdir(parents=True, exist_ok=True)

        # Create .nojekyll for GitHub Pages
        (dist_dir / ".nojekyll").write_text("", encoding="utf-8")

        # Copy core static assets & local marked.min.js bundle
        for asset in ("index.html", "styles.css", "app.js"):
            shutil.copy2(wiki_dir / asset, dist_dir / asset)
        shutil.copy2(wiki_dir / "vendor" / "marked.min.js", dist_dir / "vendor" / "marked.min.js")

        # Write subpath-safe timeline placeholder inside dist/timeline/
        (dist_dir / "timeline" / "index.html").write_text(
            _render_dist_timeline_placeholder(), encoding="utf-8"
        )

        # Write lightweight search index, entity_photos.json, supplements.json, backlinks.json
        shutil.copy2(index_path, dist_dir / "data" / "wiki_search_index.json")
        (dist_dir / "data" / "entity_photos.json").write_text(
            json.dumps(photos_payload, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )
        (dist_dir / "data" / "supplements.json").write_text(
            json.dumps(supplements_payload, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        (dist_dir / "data" / "backlinks.json").write_text(
            json.dumps(backlinks_payload, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )

        # Copy 154 canonical Track B Markdown files for lazy fetch()
        shutil.copytree(tb_content, dist_dir / "content" / "track_b_countries")

    # 5. Verify dist/ completeness if built
    if dist_dir.exists():
        expected_dist_files = [
            ".nojekyll",
            "index.html",
            "styles.css",
            "app.js",
            "vendor/marked.min.js",
            "timeline/index.html",
            "data/wiki_search_index.json",
            "data/entity_photos.json",
            "data/supplements.json",
            "data/backlinks.json",
        ]
        for rel in expected_dist_files:
            if not (dist_dir / rel).exists():
                raise FileNotFoundError(f"Built dist missing required file: {dist_dir / rel}")
        dist_md_count = len(list((dist_dir / "content" / "track_b_countries").rglob("*.md")))
        if dist_md_count != len(docs):
            raise ValueError(f"dist markdown count mismatch: {dist_md_count} != {len(docs)}")

    return {
        "docs": len(docs),
        "entities": len(entities),
        "place_aliases": len(aliases),
        "photos_summary": photos_payload["summary"],
        "supplements_count": supplements_payload["total_supplements"],
        "built_dist": not check_only,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build and verify WW2_Archive static wiki (GitHub Pages ready)")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    parser.add_argument("--check", action="store_true", help="Verify source assets, index & dist integrity")
    args = parser.parse_args()

    try:
        res = build_and_verify_wiki(Path(args.repo_root).resolve(), check_only=args.check)
    except Exception as exc:
        print(f"[WIKI BUILD FAIL] {exc}", file=sys.stderr)
        return 1

    ps = res["photos_summary"]
    print(
        f"[WIKI BUILD PASS] docs={res['docs']} | entities={res['entities']:,} | "
        f"place_aliases={res['place_aliases']:,} | "
        f"photos(verified={ps['verified']}, auto_fetched={ps['auto_fetched']}, pending={ps['pending_fetch']}) | "
        f"supplements={res['supplements_count']} | dist_written={res['built_dist']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
