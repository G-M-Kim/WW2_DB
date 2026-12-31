#!/usr/bin/env python3
"""Wikimedia Commons archival photo fetcher for all 483 Track A timeline steps.

Extends _legacy_ref/wikimedia_photo_fetcher.py across all 122 curations in
curated/track_a/timeline_v2/ (Prologue, 1936-01~1945-12, Epilogue) and writes
the unified manifest to media/timeline_photos.yaml.

ABSOLUTE SAFETY RULES:
- Existing entries with `status: verified` in media/timeline_photos.yaml are LOCKED
  and NEVER overwritten or deleted.
- Already `auto_fetched` entries with valid image_url are reused on resume unless
  `--refresh-auto` is explicitly passed.
- Saves up to 5 Wikimedia Commons candidates per step so the interactive timeline
  can switch photo candidates (`◀ / ▶`) immediately without extra live API calls.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from pipelines.common.paths import REPO_ROOT
from pipelines.track_a.validate_all_curations import discover_curation_files

API_ENDPOINT = "https://commons.wikimedia.org/w/api.php"
USER_AGENT = "WW2_Archive_Research_Bot/1.1 (https://github.com/G-M-Kim/WW2_DB; educational historical archive)"
BAD_TITLE_KEYWORDS = (
    "flag of",
    "coat of arms",
    "locator map",
    "blank map",
    "signature",
    "logo",
    "icon",
    "emblem",
    "insignia",
    "stamp",
    ".svg",
    ".pdf",
    ".djvu",
    ".ogg",
    ".webm",
    ".ogv",
)


def strip_html(raw: str) -> str:
    if not raw:
        return ""
    no_tags = re.sub(r"<[^>]+>", " ", raw)
    return re.sub(r"\s+", " ", html.unescape(no_tags)).strip()


def query_wikimedia(
    search_term: str,
    limit: int = 8,
    thumb_width: int = 1200,
    max_retries: int = 3,
    use_bitmap_filter: bool = True,
) -> List[Dict[str, Any]]:
    gsr = f"{search_term} filetype:bitmap" if use_bitmap_filter else search_term
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrnamespace": "6",
        "gsrlimit": str(limit),
        "gsrsearch": gsr,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata|mime|size",
        "iiurlwidth": str(thumb_width),
    }
    url = API_ENDPOINT + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})

    data: Optional[Dict[str, Any]] = None
    for attempt in range(max_retries):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as err:
            if err.code in (429, 500, 502, 503, 504) and attempt + 1 < max_retries:
                ra = err.headers.get("Retry-After") if err.headers else None
                backoff = float(ra) if (ra and ra.isdigit()) else (2.5 * (2 ** attempt))
                time.sleep(min(backoff, 15.0))
                continue
            raise
        except Exception:
            if attempt + 1 < max_retries:
                time.sleep(1.2 * (attempt + 1))
                continue
            raise

    if not data:
        return []

    pages = data.get("query", {}).get("pages", {}).values()
    candidates: List[Dict[str, Any]] = []
    for p in pages:
        infos = p.get("imageinfo") or []
        if not infos:
            continue
        info = infos[0]
        mime = (info.get("mime") or "").lower()
        if not mime.startswith("image/") or "svg" in mime or "tiff" in mime:
            continue
        width = int(info.get("width") or 0)
        height = int(info.get("height") or 0)
        if width and height and (width < 220 or height < 150):
            continue
        title = str(p.get("title") or "")
        title_l = title.lower()
        if any(bad in title_l for bad in BAD_TITLE_KEYWORDS):
            continue

        meta = info.get("extmetadata") or {}
        artist = strip_html((meta.get("Artist") or {}).get("value", "")) or "Wikimedia Commons Archive"
        lic = strip_html((meta.get("LicenseShortName") or {}).get("value", "")) or "Public Domain / CC"
        desc = strip_html((meta.get("ImageDescription") or {}).get("value", "")) or title.replace("File:", "")
        orig_date = strip_html((meta.get("DateTimeOriginal") or {}).get("value", ""))

        img_url = info.get("thumburl") or info.get("url")
        if not img_url:
            continue

        candidates.append(
            {
                "archive_id": title,
                "image_url": img_url,
                "source_page_url": info.get("descriptionurl")
                or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(title)}",
                "credit": artist[:100],
                "license": lic[:60],
                "date_original": orig_date[:40],
                "description": desc[:160],
                "matched_query": search_term,
            }
        )
    return candidates


def load_existing_timeline_photos(yaml_path: Path) -> Dict[str, Dict[str, Any]]:
    if not yaml_path.exists():
        return {}
    raw = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        return {}
    return {str(k): v for k, v in raw.items() if isinstance(v, dict)}


def write_timeline_photos_yaml(entries: Dict[str, Dict[str, Any]], yaml_path: Path) -> None:
    yaml_path.parent.mkdir(parents=True, exist_ok=True)
    header = (
        "# media/timeline_photos.yaml — Track A 타임라인 스텝 아카이브 사진 매니페스트\n"
        "# ABSOLUTE RULE: Entries with status: \"verified\" are locked and NEVER overwritten or deleted.\n\n"
    )
    body = yaml.safe_dump(entries, allow_unicode=True, sort_keys=False, width=1000)
    yaml_path.write_text(header + body, encoding="utf-8")


def collect_all_timeline_steps(curated_root: Path) -> List[Dict[str, Any]]:
    steps_meta: List[Dict[str, Any]] = []
    for cpath in discover_curation_files(curated_root):
        data = json.loads(cpath.read_text(encoding="utf-8"))
        doc_id = str(data.get("doc_id") or "")
        for st in data.get("steps", []):
            media = st.get("media") or {}
            steps_meta.append(
                {
                    "step_id": str(st["step_id"]),
                    "doc_id": doc_id,
                    "date_badge": str(st.get("date_badge") or ""),
                    "spine_title": str(st.get("spine_title") or ""),
                    "caption": str(media.get("caption") or ""),
                    "search_keywords": list(media.get("search_keywords") or []),
                }
            )
    return steps_meta


def _build_query_tiers(search_keywords: List[str]) -> List[str]:
    """Generate progressive queries: exact keywords -> 3-word distilled -> 2-word core."""
    tier1: List[str] = []
    tier2: List[str] = []
    tier3: List[str] = []
    seen = set()

    def _add(target: List[str], q: str) -> None:
        qn = re.sub(r"\s+", " ", (q or "").strip())
        if len(qn) >= 4 and qn.lower() not in seen:
            seen.add(qn.lower())
            target.append(qn)

    for kw in search_keywords:
        _add(tier1, kw)
        tokens = [t for t in re.split(r"\s+", (kw or "").strip()) if t]
        # Strip generic archive suffixes for tighter Wikimedia search
        clean_tokens = [
            t for t in tokens
            if t.lower() not in ("bundesarchiv", "photo", "archive", "photograph", "image")
        ]
        if len(clean_tokens) >= 3:
            _add(tier2, " ".join(clean_tokens[:3]))
        if len(clean_tokens) >= 2:
            # Prefer non-year tokens for 2-word core query
            non_yr = [t for t in clean_tokens if not re.match(r"^(19\d{2}|20\d{2})$", t)]
            if len(non_yr) >= 2:
                _add(tier3, " ".join(non_yr[:2]))
            else:
                _add(tier3, " ".join(clean_tokens[:2]))

    # Interleave exact -> distilled 3-word -> 2-word core so most steps match in 1-2 queries
    interleaved: List[str] = []
    for bucket in (tier1[:1], tier2[:1], tier3[:1], tier1[1:2], tier2[1:2]):
        for q in bucket:
            if q not in interleaved:
                interleaved.append(q)
    return interleaved[:5]


def _fetch_single_step_candidates(st: Dict[str, Any], delay: float) -> Tuple[List[Dict[str, Any]], int]:
    candidates: List[Dict[str, Any]] = []
    seen_urls = set()
    errs = 0
    queries = _build_query_tiers(st.get("search_keywords") or [])
    for q_idx, kw in enumerate(queries):
        try:
            use_bmp = q_idx == 0
            found = query_wikimedia(kw, limit=5, thumb_width=1200, use_bitmap_filter=use_bmp)
            for item in found:
                if item["image_url"] not in seen_urls:
                    seen_urls.add(item["image_url"])
                    candidates.append(item)
            if delay > 0:
                time.sleep(delay)
            if len(candidates) >= 2:
                break
        except Exception as exc:
            errs += 1
            print(f"  [WARN] [{st['step_id']}] query failed ({kw}): {exc}", flush=True)
            time.sleep(max(delay * 3, 1.5))
    return candidates[:5], errs


def fetch_all_timeline_photos(
    repo_root: Path = REPO_ROOT,
    delay: float = 0.12,
    refresh_auto: bool = False,
    limit_steps: Optional[int] = None,
    dry_run: bool = False,
    workers: int = 4,
) -> Dict[str, Any]:
    root = Path(repo_root).resolve()
    curated_root = root / "curated" / "track_a" / "timeline_v2"
    yaml_path = root / "media" / "timeline_photos.yaml"

    existing = load_existing_timeline_photos(yaml_path)
    steps = collect_all_timeline_steps(curated_root)
    if limit_steps is not None:
        steps = steps[:limit_steps]

    # Preserve all verified entries unconditionally (even if not in current slice)
    output: Dict[str, Dict[str, Any]] = {}
    for k, v in existing.items():
        if str(v.get("status", "")).lower() == "verified":
            output[k] = dict(v)

    verified_kept = 0
    reused_auto = 0
    newly_fetched = 0
    pending_count = 0
    errors_count = 0
    to_fetch: List[Dict[str, Any]] = []

    for st in steps:
        sid = st["step_id"]
        prev = existing.get(sid)

        # 1) Verified lock: NEVER overwrite
        if prev and str(prev.get("status", "")).lower() == "verified":
            output[sid] = dict(prev)
            verified_kept += 1
            continue

        # 2) Reuse existing auto_fetched unless refresh_auto requested
        if not refresh_auto and prev and str(prev.get("status", "")).lower() == "auto_fetched" and prev.get("image_url"):
            output[sid] = dict(prev)
            reused_auto += 1
            continue

        if dry_run:
            output[sid] = prev or {
                "doc_id": st["doc_id"],
                "date_badge": st["date_badge"],
                "spine_title": st["spine_title"],
                "status": "pending_fetch",
                "image_url": None,
                "source_page_url": None,
                "archive_id": None,
                "credit": None,
                "license": None,
                "caption": st["caption"],
                "search_keywords": st["search_keywords"],
                "candidates": [],
            }
            pending_count += 1
            continue

        to_fetch.append(st)

    # 3) Concurrent polite Wikimedia Commons fetch with periodic checkpoints
    if to_fetch:
        completed = 0
        with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
            fut_map = {pool.submit(_fetch_single_step_candidates, st, delay): st for st in to_fetch}
            for fut in as_completed(fut_map):
                st = fut_map[fut]
                sid = st["step_id"]
                completed += 1
                try:
                    candidates, errs = fut.result()
                    errors_count += errs
                except Exception as exc:
                    candidates = []
                    errors_count += 1
                    print(f"  [WARN] [{sid}] worker error: {exc}", flush=True)

                if candidates:
                    top = candidates[0]
                    output[sid] = {
                        "doc_id": st["doc_id"],
                        "date_badge": st["date_badge"],
                        "spine_title": st["spine_title"],
                        "status": "auto_fetched",
                        "image_url": top["image_url"],
                        "source_page_url": top["source_page_url"],
                        "archive_id": top["archive_id"],
                        "credit": top["credit"],
                        "license": top["license"],
                        "caption": st["caption"],
                        "search_keywords": st["search_keywords"],
                        "candidates": candidates[:5],
                    }
                    newly_fetched += 1
                else:
                    output[sid] = {
                        "doc_id": st["doc_id"],
                        "date_badge": st["date_badge"],
                        "spine_title": st["spine_title"],
                        "status": "pending_fetch",
                        "image_url": None,
                        "source_page_url": None,
                        "archive_id": None,
                        "credit": None,
                        "license": None,
                        "caption": st["caption"],
                        "search_keywords": st["search_keywords"],
                        "candidates": [],
                    }
                    pending_count += 1

                if completed % 40 == 0 or completed == len(to_fetch):
                    # Preserve canonical step order when writing YAML
                    ordered = {s["step_id"]: output[s["step_id"]] for s in steps if s["step_id"] in output}
                    for k, v in output.items():
                        if k not in ordered:
                            ordered[k] = v
                    write_timeline_photos_yaml(ordered, yaml_path)
                    print(
                        f"  [Progress {completed}/{len(to_fetch)}] newly_fetched={newly_fetched} "
                        f"reused={reused_auto} verified={verified_kept} pending={pending_count} errors={errors_count}",
                        flush=True,
                    )

    ordered_final = {s["step_id"]: output[s["step_id"]] for s in steps if s["step_id"] in output}
    for k, v in output.items():
        if k not in ordered_final:
            ordered_final[k] = v
    write_timeline_photos_yaml(ordered_final, yaml_path)
    return {
        "total_steps": len(steps),
        "verified_kept": verified_kept,
        "reused_auto": reused_auto,
        "newly_fetched": newly_fetched,
        "pending_fetch": pending_count,
        "errors": errors_count,
        "yaml_path": str(yaml_path),
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Fetch Wikimedia Commons archival photos for Track A timeline steps")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    parser.add_argument("--delay", type=float, default=0.12, help="Delay between Wikimedia API queries (seconds)")
    parser.add_argument("--workers", type=int, default=4, help="Number of polite concurrent workers")
    parser.add_argument("--refresh-auto", action="store_true", help="Re-fetch existing auto_fetched entries (never touches verified)")
    parser.add_argument("--limit", type=int, default=None, help="Limit number of steps (for testing)")
    parser.add_argument("--dry-run", action="store_true", help="Populate manifest skeleton without network calls")
    args = parser.parse_args(argv)

    res = fetch_all_timeline_photos(
        repo_root=Path(args.repo_root),
        delay=args.delay,
        refresh_auto=args.refresh_auto,
        limit_steps=args.limit,
        dry_run=args.dry_run,
        workers=args.workers,
    )
    print(
        f"[Timeline Photos DONE] total={res['total_steps']} | verified={res['verified_kept']} | "
        f"auto_fetched={res['newly_fetched'] + res['reused_auto']} | pending={res['pending_fetch']} | "
        f"errors={res['errors']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
