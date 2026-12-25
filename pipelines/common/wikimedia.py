"""Wikimedia Commons photo fetcher and verified-photo lock manager.

Inherits and generalizes _legacy_ref/wikimedia_photo_fetcher.py for both:
- media/entity_photos.yaml (Track B entities: categories 01~09, 16~19)
- media/timeline_photos.yaml (Track A timeline steps)

ABSOLUTE INVARIANT: Any entry with `status: verified` is strictly preserved and
NEVER overwritten or deleted on re-run.
"""

from __future__ import annotations

import html
import json
import os
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List

import yaml

API_ENDPOINT = "https://commons.wikimedia.org/w/api.php"
DEFAULT_USER_AGENT = os.environ.get(
    "WIKIMEDIA_USER_AGENT",
    "WW2_Archive_Research_Bot/2.0 (https://github.com/G-M-Kim/WW2_DB; educational historical archive)",
)
BAD_TITLE_KEYWORDS = (
    "flag of",
    "coat of arms",
    "locator map",
    "blank map",
    "signature",
    "logo",
    "icon",
    ".svg",
    ".pdf",
    ".djvu",
    ".ogg",
    ".webm",
)


def strip_html(raw: str) -> str:
    if not raw:
        return ""
    no_tags = re.sub(r"<[^>]+>", " ", raw)
    return re.sub(r"\s+", " ", html.unescape(no_tags)).strip()


def query_wikimedia(search_term: str, limit: int = 5, thumb_width: int = 1200) -> List[Dict[str, str]]:
    """Query Wikimedia Commons File namespace for bitmap historical photographs."""
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrnamespace": "6",
        "gsrlimit": str(limit),
        "gsrsearch": f"{search_term} filetype:bitmap",
        "prop": "imageinfo",
        "iiprop": "url|extmetadata|mime",
        "iiurlwidth": str(thumb_width),
    }
    url = API_ENDPOINT + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": DEFAULT_USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    pages = data.get("query", {}).get("pages", {}).values()
    candidates: List[Dict[str, str]] = []
    for p in pages:
        infos = p.get("imageinfo") or []
        if not infos:
            continue
        info = infos[0]
        mime = (info.get("mime") or "").lower()
        if not mime.startswith("image/") or "svg" in mime or "tiff" in mime:
            continue
        title = p.get("title", "")
        title_l = title.lower()
        if any(bad in title_l for bad in BAD_TITLE_KEYWORDS):
            continue

        meta = info.get("extmetadata") or {}
        artist = strip_html((meta.get("Artist") or {}).get("value", "")) or "Wikimedia Commons Archive"
        lic = strip_html((meta.get("LicenseShortName") or {}).get("value", "")) or "Public Domain / CC"
        desc = strip_html((meta.get("ImageDescription") or {}).get("value", "")) or title.replace("File:", "")
        orig_date = strip_html((meta.get("DateTimeOriginal") or {}).get("value", ""))

        candidates.append(
            {
                "archive_id": title,
                "image_url": info.get("thumburl") or info.get("url") or "",
                "source_page_url": info.get("descriptionurl")
                or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(title)}",
                "credit": artist[:100],
                "license": lic,
                "date_original": orig_date[:40],
                "description": desc[:160],
                "matched_query": search_term,
            }
        )
    return candidates


def load_verified_media_yaml(yaml_path: str | Path) -> Dict[str, Dict[str, Any]]:
    """Load existing media YAML and return ONLY entries where status == 'verified'."""
    yp = Path(yaml_path)
    if not yp.exists():
        return {}
    raw = yaml.safe_load(yp.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        return {}
    verified: Dict[str, Dict[str, Any]] = {}
    for key, val in raw.items():
        if isinstance(val, dict) and str(val.get("status", "")).strip().lower() == "verified":
            verified[str(key)] = dict(val)
    return verified


def write_media_yaml(
    entries: Dict[str, Dict[str, Any]],
    yaml_path: str | Path,
    header_comment: str,
) -> int:
    """Write media YAML while strictly preserving all pre-existing `status: verified` entries."""
    yp = Path(yaml_path)
    yp.parent.mkdir(parents=True, exist_ok=True)
    verified_existing = load_verified_media_yaml(yp)

    merged: Dict[str, Dict[str, Any]] = {}
    # Start with generated entries, then enforce verified lock (never overwrite or delete!)
    for key, rec in entries.items():
        if key in verified_existing:
            merged[key] = verified_existing[key]
        else:
            merged[key] = rec
    for key, vrec in verified_existing.items():
        if key not in merged:
            merged[key] = vrec

    lines = [
        f"# {header_comment}",
        "# ABSOLUTE RULE: Entries with status: \"verified\" are locked and NEVER overwritten or deleted.",
        "",
    ]
    if merged:
        dumped = yaml.safe_dump(
            merged,
            allow_unicode=True,
            sort_keys=True,
            default_flow_style=False,
            width=120,
        )
        lines.append(dumped.rstrip())
    else:
        lines.append("{}")
    yp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(verified_existing)


def fetch_photos_for_manifest(
    entries: Dict[str, Dict[str, Any]],
    verified_keys: set[str],
    delay: float = 0.6,
    max_fetch: int = 0,
) -> Dict[str, int]:
    """Optionally enrich non-verified entries via Wikimedia Commons API (--fetch-photos)."""
    stats = {"auto_fetched": 0, "kept_verified": 0, "pending_fetch": 0, "errors": 0}
    fetched_attempts = 0

    for key, rec in entries.items():
        if key in verified_keys or str(rec.get("status", "")).lower() == "verified":
            stats["kept_verified"] += 1
            continue
        if max_fetch > 0 and fetched_attempts >= max_fetch:
            stats["pending_fetch"] += 1
            continue

        keywords = rec.get("search_keywords") or []
        candidates: List[Dict[str, str]] = []
        for kw in keywords[:2]:
            try:
                found = query_wikimedia(kw, limit=5)
                fetched_attempts += 1
                for item in found:
                    if not any(c["image_url"] == item["image_url"] for c in candidates):
                        candidates.append(item)
                time.sleep(delay)
                if candidates:
                    break
            except Exception:
                stats["errors"] += 1

        if candidates:
            top = candidates[0]
            rec["status"] = "auto_fetched"
            rec["image_url"] = top["image_url"]
            rec["source_page_url"] = top["source_page_url"]
            rec["wikimedia_archive_id"] = top["archive_id"]
            rec["credit"] = top["credit"]
            rec["license"] = top["license"]
            stats["auto_fetched"] += 1
        else:
            rec["status"] = "pending_fetch"
            stats["pending_fetch"] += 1

    return stats
