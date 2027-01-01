#!/usr/bin/env python3
"""Static Interactive Timeline Builder for WW2_Archive (GitHub Pages subpath-safe).

Compiles live SSOT sources into single-period lazy-fetchable JSON bundles under
`web/wiki/dist/timeline/` (and updates `dist_data/timeline_steps.json` + `dist_data/backlinks.json`):
- `curated/track_a/timeline_v2/**` (Prologue, 1936-01~1945-12, Epilogue = 122 curations)
- `content/track_a_timeline/**` (LIVE Markdown sync: edits made directly on GitHub override cached fields!)
- `data/track_a/full_json/**` (structured event metadata & source tables)
- `media/timeline_photos.yaml` (preserving all `status: verified` overrides + Wikimedia candidates)
- `issues/master_issues_all.json` (live ISS-xxx status lookup per period)
- `dist_data/backlinks.json` (bidirectional Track A <-> Track B Wiki links)

Zero Node.js/npm dependencies — standalone Python script.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml

TIMELINE_DIR = Path(__file__).resolve().parent
REPO_ROOT = TIMELINE_DIR.parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from pipelines.common.build_backlinks import (
    TRACK_B_CODE_RE,
    build_all_backlinks,
    load_track_b_catalog,
    resolve_track_b_ref,
)
from pipelines.common.markdown_utils import parse_yaml_frontmatter, strip_md_bold
from pipelines.track_a.validate_all_curations import discover_curation_files

REQUIRED_TIMELINE_ASSETS = ("index.html", "styles.css", "app.js")

# Canonical theater buckets for unified cross-year filtering
THEATER_KEYWORDS: List[Tuple[str, Tuple[str, ...]]] = [
    ("유럽·서부전선", ("서유럽", "프랑스", "영국", "독일", "베를린", "런던", "파리", "노르망디", "아르덴", "라인", "스페인", "벨기에", "네덜란드", "노르웨이", "유럽", "발칸", "이탈리아", "스위스", "제네바", "폴란드")),
    ("동부전선·소련", ("동부전선", "소련", "모스크바", "스탈린그라드", "레닌그라드", "쿠르스크", "우크라이나", "벨라루스", "크림", "동유럽", "핀란드", "카렐리야")),
    ("태평양·동아시아", ("태평양", "동아시아", "일본", "도쿄", "중국", "난징", "충칭", "만주", "진주만", "미드웨이", "과달카날", "오키나와", "이오지마", "필리핀", "동남아", "버마", "싱가포르", "인도", "오세아니아", "호주", "뉴기니", "히로시마", "나가사키")),
    ("지중해·북아프리카", ("북아프리카", "지중해", "엘 알라메인", "토브루크", "튀니지", "리비아", "이집트", "시칠리아", "몰타", "그리스", "크레타", "동아프리카", "에티오피아", "아프리카")),
    ("대서양·해전", ("대서양", "북극해", "비스케이", "U보트", "호송선단", "북해")),
    ("북미·미주", ("북미", "미국", "워싱턴", "뉴욕", "캐나다", "미주", "남미", "중남미", "멕시코", "브라질")),
    ("중동", ("중동", "팔레스타인", "이라크", "이란", "시리아", "레바논", "터키")),
]

_LIVE_ANCHOR_RE = re.compile(r'<a\s+id="([^"]+)"></a>')
_KNOWN_FIELD_NAMES = (
    r"날짜·지역|날짜|일시·지역|사건명|배경 및 원인|전개 및 수단|결과|"
    r"관련 주체·지휘관|군사 사건 기재 요소|출처 식별"
)
_LIVE_FIELD_RE = re.compile(r"^\s*[-*]\s+\*\*([^*:]+?):?\*\*:?\s*(.*)$")
_LIVE_WRAP_FIELD_RE = re.compile(rf"^\s*[-*]\s+\*\*({_KNOWN_FIELD_NAMES})\s*:\s*(.*)$")
_LIVE_PLAIN_FIELD_RE = re.compile(rf"^\s*[-*]\s+({_KNOWN_FIELD_NAMES})\s*:\s*(.*)$")


def parse_live_markdown_events(md_path: Path) -> Dict[str, Dict[str, Any]]:
    """Parse live Track A canonical Markdown by <a id="..."></a> anchors so direct GitHub edits propagate."""
    if not md_path.exists():
        return {}
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    anchor_positions: List[Tuple[int, str]] = []
    for idx, ln in enumerate(lines):
        m = _LIVE_ANCHOR_RE.search(ln)
        if m:
            anchor_positions.append((idx, m.group(1)))

    by_anchor: Dict[str, Dict[str, Any]] = {}
    for pos_i, (start_idx, anchor_id) in enumerate(anchor_positions):
        end_idx = anchor_positions[pos_i + 1][0] if pos_i + 1 < len(anchor_positions) else len(lines)
        block_lines: List[str] = []
        for ln in lines[start_idx + 1 : end_idx]:
            s = ln.strip()
            # Stop at major section or verification block boundary
            if re.match(r"^##\s+", s) and not re.match(r"^###", s):
                break
            if re.match(r"^###\s+(?:10|[1-9])\.\s+", s):
                break
            block_lines.append(ln)

        parsed: Dict[str, Any] = {
            "anchor_id": anchor_id,
            "heading": "",
            "date_region": "",
            "title": "",
            "background": "",
            "development": "",
            "result": "",
            "actors": "",
            "military_details": "",
            "extra_lines": [],
            "raw_markdown": "\n".join(block_lines).strip(),
        }
        for bln in block_lines:
            s = bln.strip()
            if not s:
                continue
            if s.startswith("#### ") and not parsed["heading"]:
                parsed["heading"] = s[5:].strip()
                continue
            bold_wrapped = False
            fm = _LIVE_FIELD_RE.match(bln)
            if not fm:
                fm = _LIVE_WRAP_FIELD_RE.match(bln)
                if fm:
                    bold_wrapped = True
            if not fm:
                fm = _LIVE_PLAIN_FIELD_RE.match(bln)
            if fm:
                key = fm.group(1).strip().rstrip(":")
                val = fm.group(2).strip()
                if bold_wrapped and val and not val.startswith("**"):
                    val = f"**{val}"
                if "날짜" in key or "일시" in key:
                    parsed["date_region"] = val
                elif "사건명" in key or "제목" in key:
                    parsed["title"] = re.sub(r"\*{2,}", "", strip_md_bold(val)).strip().rstrip(":").strip()
                elif "배경" in key:
                    parsed["background"] = (parsed["background"] + "\n" + val).strip()
                elif "전개" in key:
                    parsed["development"] = (parsed["development"] + "\n" + val).strip()
                elif "결과" in key:
                    parsed["result"] = (parsed["result"] + "\n" + val).strip()
                elif "주체" in key or "지휘관" in key:
                    parsed["actors"] = (parsed["actors"] + "\n" + val).strip()
                elif "군사 사건" in key:
                    parsed["military_details"] = (parsed["military_details"] + "\n" + val).strip()
                elif "출처" in key:
                    continue
                else:
                    entry = f"**{key}:** {val}" if val else key
                    parsed["development"] = (parsed["development"] + "\n" + entry).strip()
            else:
                parsed["extra_lines"].append(s)

        by_anchor[anchor_id] = parsed
    return by_anchor


def infer_canonical_theaters(text_blob: str, fallback_theaters: List[str]) -> List[str]:
    """Map heterogeneous theater/location strings into clean canonical filter buckets."""
    found: List[str] = []
    hay = text_blob or ""
    for bucket, keywords in THEATER_KEYWORDS:
        if any(kw in hay for kw in keywords):
            found.append(bucket)
    if not found and fallback_theaters:
        fb_hay = " ".join(fallback_theaters)
        for bucket, keywords in THEATER_KEYWORDS:
            if any(kw in fb_hay for kw in keywords):
                found.append(bucket)
    if not found:
        found.append("글로벌·기타")
    return found


def _load_full_json_doc(repo_root: Path, doc_id: str) -> Tuple[Optional[Dict[str, Any]], Optional[Path]]:
    fj_root = repo_root / "data" / "track_a" / "full_json"
    content_root = repo_root / "content" / "track_a_timeline"
    if doc_id.startswith("PRE-"):
        return (
            json.loads((fj_root / "prewar" / f"{doc_id}.json").read_text(encoding="utf-8"))
            if (fj_root / "prewar" / f"{doc_id}.json").exists()
            else None,
            content_root / "00_prewar_background" / f"{doc_id}.md",
        )
    if doc_id.startswith("POST-"):
        return (
            json.loads((fj_root / "postwar" / f"{doc_id}.json").read_text(encoding="utf-8"))
            if (fj_root / "postwar" / f"{doc_id}.json").exists()
            else None,
            content_root / "99_postwar_settlement" / f"{doc_id}.md",
        )
    year = doc_id[:4]
    jp = fj_root / year / f"{doc_id}.json"
    mp = content_root / year / f"{doc_id}.md"
    return (json.loads(jp.read_text(encoding="utf-8")) if jp.exists() else None, mp)


def _build_wiki_events_and_sources_for_doc(
    repo_root: Path,
    doc_id: str,
    backlinks_a_to_b: Dict[str, List[Dict[str, str]]],
    tb_by_id: Dict[str, Dict[str, str]],
    tb_by_cc_cat: Dict[Tuple[str, str], Dict[str, str]],
) -> Tuple[Dict[str, Dict[str, Any]], Dict[str, Dict[str, Any]]]:
    """Combine full_json + LIVE canonical Markdown edits into compact drawer lookup maps."""
    fj, md_path = _load_full_json_doc(repo_root, doc_id)
    if not fj:
        return {}, {}

    live_by_anchor = parse_live_markdown_events(md_path) if md_path else {}
    wiki_events: Dict[str, Dict[str, Any]] = {}
    wiki_sources: Dict[str, Dict[str, Any]] = {}

    ver = fj.get("verification") or {}
    for src in ver.get("sources") or []:
        sid = str(src.get("id") or "").strip()
        if sid:
            wiki_sources[sid] = {
                "id": sid,
                "title": str(src.get("title") or ""),
                "author": str(src.get("author") or ""),
                "date": str(src.get("date") or ""),
                "identifier": str(src.get("identifier") or ""),
                "location": str(src.get("location") or ""),
                "read_status": str(src.get("read_status") or ""),
            }

    def _extract_live_tb_refs(blob: str, ev_id: str) -> List[Dict[str, str]]:
        refs: List[Dict[str, str]] = []
        seen = set()
        for existing in backlinks_a_to_b.get(ev_id, []):
            if existing["doc_id"] not in seen:
                seen.add(existing["doc_id"])
                refs.append(existing)
        for m in TRACK_B_CODE_RE.finditer(blob or ""):
            r = resolve_track_b_ref(m.group(1), m.group(2), m.group(3), tb_by_id, tb_by_cc_cat)
            if r and r["doc_id"] not in seen:
                seen.add(r["doc_id"])
                refs.append(
                    {
                        "doc_id": r["doc_id"],
                        "doc_slug": r["doc_slug"],
                        "github_path": r["github_path"],
                        "title": r["title"],
                        "country_name": r["country_name"],
                        "category_name": r["category_name"],
                        "wiki_url": r["wiki_url"],
                    }
                )
        return refs

    # 1) Monthly events
    for per in fj.get("periods") or []:
        for cat in per.get("categories") or []:
            for ev in cat.get("events") or []:
                ev_id = str(ev.get("event_id") or "").strip()
                if not ev_id:
                    continue
                anchor_id = str(ev.get("anchor_id") or ev.get("anchor", "").lstrip("#"))
                live = live_by_anchor.get(anchor_id) or {}

                date_region = live.get("date_region") or ev.get("date_region") or ""
                title = live.get("title") or ev.get("title") or ""
                background = live.get("background") or ev.get("background") or ""
                development = live.get("development") or ev.get("development") or ""
                result = live.get("result") or ev.get("result") or ""
                actors = live.get("actors") or ev.get("actors") or ""
                military_details = live.get("military_details") or ev.get("military_details") or ""
                extra_lines = live.get("extra_lines") if live.get("extra_lines") else (ev.get("extra_lines") or [])

                # Append extra prose lines cleanly to development if not already included
                if extra_lines and not development:
                    development = "\n".join(extra_lines)
                elif extra_lines:
                    extra_str = "\n".join(l for l in extra_lines if l not in development)
                    if extra_str:
                        development = (development + "\n" + extra_str).strip()

                blob = "\n".join([date_region, title, background, development, result, actors, military_details])
                tb_links = _extract_live_tb_refs(blob, ev_id)
                origin = ev.get("origin") or {}

                wiki_events[ev_id] = {
                    "event_id": ev_id,
                    "doc_id": doc_id,
                    "category": str(ev.get("category") or cat.get("category") or ""),
                    "start_date": str(ev.get("start_date") or ""),
                    "date_region": date_region,
                    "title": title,
                    "background": background,
                    "development": development,
                    "result": result,
                    "actors": actors,
                    "military_details": military_details,
                    "sources": list(ev.get("sources") or []),
                    "linked_issues": list(ev.get("linked_issues") or []),
                    "inline_flags": list(ev.get("inline_flags") or []),
                    "origin_part": str(origin.get("part_title") or ev.get("origin_part") or doc_id),
                    "track_b_links": tb_links,
                    "source_md_path": f"content/track_a_timeline/{doc_id[:4]}/{doc_id}.md",
                    "anchor": f"#{anchor_id}" if anchor_id else "",
                }

    # 2) Narrative sections (PRE-01..04, POST-01)
    for sec in fj.get("narrative_sections") or []:
        ev_id = str(sec.get("event_id") or "").strip()
        if not ev_id:
            continue
        anchor_id = str(sec.get("anchor_id") or sec.get("anchor", "").lstrip("#"))
        live = live_by_anchor.get(anchor_id) or {}
        heading = str(sec.get("heading") or ev_id)
        body_text = live.get("raw_markdown") or "\n".join(sec.get("lines") or [])
        tb_links = _extract_live_tb_refs(heading + "\n" + body_text, ev_id)
        subdir = "00_prewar_background" if doc_id.startswith("PRE-") else "99_postwar_settlement"

        wiki_events[ev_id] = {
            "event_id": ev_id,
            "doc_id": doc_id,
            "category": "전전 배경 서사" if doc_id.startswith("PRE-") else "전후 처리 서사",
            "start_date": str(sec.get("date") or doc_id),
            "date_region": doc_id,
            "title": heading,
            "background": "",
            "development": body_text,
            "result": "",
            "actors": "",
            "military_details": "",
            "sources": list(wiki_sources.keys())[:25],
            "linked_issues": [it.get("issue_id") for it in (ver.get("issues") or []) if it.get("issue_id")],
            "inline_flags": [],
            "origin_part": doc_id,
            "track_b_links": tb_links,
            "source_md_path": f"content/track_a_timeline/{subdir}/{doc_id}.md",
            "anchor": f"#{anchor_id}" if anchor_id else "",
        }

    return wiki_events, wiki_sources


def _default_period_title(period_key: str, data: Dict[str, Any]) -> str:
    if data.get("month_title"):
        return str(data["month_title"])
    if period_key == "PROLOGUE":
        return "프롤로그 (1919~1935) — 제2차 세계대전의 전사(前史)와 위기의 축적"
    if period_key == "EPILOGUE":
        return "에필로그 (1945~) — 전후 처리, 전범 재판 및 냉전 질서의 성립"
    m = re.match(r"^(\d{4})-(\d{2})$", period_key)
    if m:
        year, mon = m.group(1), int(m.group(2))
        spines = [str(st.get("spine_title") or "").strip() for st in data.get("steps", []) if st.get("spine_title")]
        highlight = " · ".join(spines[:2])
        return f"{year}년 {mon}월" + (f" — {highlight}" if highlight else "")
    return period_key


def _check_timeline_relative_paths(tl_dir: Path) -> List[str]:
    errors: List[str] = []
    html_text = (tl_dir / "index.html").read_text(encoding="utf-8")
    for m in re.finditer(r'(?:src|href)=["\'](/[^"\']+)["\']', html_text):
        errors.append(f"Absolute root path in timeline/index.html: {m.group(1)}")
    js_text = (tl_dir / "app.js").read_text(encoding="utf-8")
    for m in re.finditer(r'fetch\(\s*["\'](/[^"\']+)["\']', js_text):
        errors.append(f"Absolute root fetch() in timeline/app.js: {m.group(1)}")
    return errors


def build_timeline_site(
    repo_root: Path = REPO_ROOT,
    out_dir: Optional[Path] = None,
    check_only: bool = False,
    refresh_backlinks: bool = True,
) -> Dict[str, Any]:
    root = Path(repo_root).resolve()
    tl_src_dir = root / "web" / "timeline"
    curated_root = root / "curated" / "track_a" / "timeline_v2"
    dist_tl_dir = out_dir or (root / "web" / "wiki" / "dist" / "timeline")

    # 1. Verify source assets & subpath-safe relative paths
    for asset in REQUIRED_TIMELINE_ASSETS:
        p = tl_src_dir / asset
        if not p.exists() or p.stat().st_size == 0:
            raise FileNotFoundError(f"Missing or empty required timeline asset: {p}")
    rel_errs = _check_timeline_relative_paths(tl_src_dir)
    if rel_errs:
        raise ValueError("; ".join(rel_errs))

    # 2. Refresh or load bidirectional backlinks
    backlinks_path = root / "dist_data" / "backlinks.json"
    if refresh_backlinks and not check_only:
        backlinks_data = build_all_backlinks(root, write_output=True)
    elif backlinks_path.exists():
        backlinks_data = json.loads(backlinks_path.read_text(encoding="utf-8"))
    else:
        backlinks_data = build_all_backlinks(root, write_output=False)
    backlinks_a_to_b = backlinks_data.get("a_to_b") or {}
    tb_by_id, tb_by_cc_cat = load_track_b_catalog(root)

    # 3. Load media/timeline_photos.yaml (verified + auto_fetched)
    photos_yaml = root / "media" / "timeline_photos.yaml"
    photos_map: Dict[str, Dict[str, Any]] = {}
    if photos_yaml.exists():
        raw_p = yaml.safe_load(photos_yaml.read_text(encoding="utf-8")) or {}
        if isinstance(raw_p, dict):
            photos_map = {str(k): v for k, v in raw_p.items() if isinstance(v, dict)}

    # 4. Load issues/master_issues_all.json for drawer ISS-xxx live status cards
    issues_all_path = root / "issues" / "master_issues_all.json"
    issues_by_id: Dict[str, Dict[str, Any]] = {}
    if issues_all_path.exists():
        raw_i = json.loads(issues_all_path.read_text(encoding="utf-8"))
        for it in raw_i.get("issues", []):
            iid = str(it.get("issue_id") or "").strip()
            if iid:
                issues_by_id[iid] = {
                    "issue_id": iid,
                    "status": str(it.get("status") or "open"),
                    "raw_status": str(it.get("raw_status") or "미해결"),
                    "backlog_group": str(it.get("backlog_group") or ""),
                    "issue_type": str(it.get("issue_type") or ""),
                    "topic": str(it.get("topic") or "")[:140],
                    "method": str(it.get("method") or "")[:140],
                    "related_doc": str(it.get("related_doc") or ""),
                }

    # 4b. Load Track A verified Deep Research supplements (content/supplements/track_a/*_verified.md)
    supplements_by_issue: Dict[str, Dict[str, Any]] = {}
    ta_supp_dir = root / "content" / "supplements" / "track_a"
    if ta_supp_dir.exists():
        for sp in sorted(ta_supp_dir.glob("*_verified.md")):
            s_meta, s_body = parse_yaml_frontmatter(sp.read_text(encoding="utf-8"))
            iid = str(s_meta.get("issue_id") or "").strip().upper()
            if not iid:
                continue
            supplements_by_issue[iid] = {
                "issue_id": iid,
                "brief_id": str(s_meta.get("brief_id") or ""),
                "target_doc": str(s_meta.get("target_doc") or ""),
                "verdict": str(s_meta.get("verdict") or "resolved"),
                "verified_at": str(s_meta.get("verified_at") or ""),
                "body_markdown": s_body.strip()[:3200],
            }

    curation_files = discover_curation_files(curated_root)
    if not curation_files:
        raise FileNotFoundError(f"No curation JSON files found in {curated_root}")

    periods_dir = dist_tl_dir / "data" / "periods"
    if not check_only:
        dist_tl_dir.mkdir(parents=True, exist_ok=True)
        periods_dir.mkdir(parents=True, exist_ok=True)
        for asset in REQUIRED_TIMELINE_ASSETS:
            shutil.copy2(tl_src_dir / asset, dist_tl_dir / asset)

    manifest_periods: List[Dict[str, Any]] = []
    compact_steps_index: List[Dict[str, Any]] = []
    photo_stats: Counter[str] = Counter()
    total_events_built = 0
    total_steps_built = 0

    for cpath in curation_files:
        raw = json.loads(cpath.read_text(encoding="utf-8"))
        doc_id = str(raw.get("doc_id") or "").strip()
        if doc_id == "PROLOGUE":
            period_key = "PROLOGUE"
            kind = "prologue"
            year_val = "PROLOGUE"
            month_val = ""
            label_short = "프롤로그 (1919~1935)"
            source_doc_ids = ["PRE-01", "PRE-02", "PRE-03", "PRE-04"]
        elif doc_id == "POST-01":
            period_key = "EPILOGUE"
            kind = "epilogue"
            year_val = "EPILOGUE"
            month_val = ""
            label_short = "에필로그 (1945~)"
            source_doc_ids = ["POST-01"]
        else:
            period_key = doc_id
            kind = "month"
            year_val = doc_id[:4]
            month_val = doc_id[5:7] if len(doc_id) >= 7 else ""
            label_short = f"{year_val}년 {int(month_val)}월" if month_val.isdigit() else doc_id
            source_doc_ids = [doc_id]

        # Build live wiki_events & wiki_sources for all source docs in this period
        period_wiki_events: Dict[str, Dict[str, Any]] = {}
        period_wiki_sources: Dict[str, Dict[str, Any]] = {}
        for s_doc_id in source_doc_ids:
            we, ws = _build_wiki_events_and_sources_for_doc(
                root, s_doc_id, backlinks_a_to_b, tb_by_id, tb_by_cc_cat
            )
            period_wiki_events.update(we)
            period_wiki_sources.update(ws)

        period_issue_ids = set()
        normalized_steps: List[Dict[str, Any]] = []
        period_theaters_set = set()
        t3_cnt = 0
        t2_cnt = 0
        t1_cnt = 0
        merged_cnt = 0

        for st in raw.get("steps", []):
            sid = str(st["step_id"])
            raw_media = dict(st.get("media") or {})
            ym = photos_map.get(sid) or {}

            # Merge media: verified YAML > auto_fetched YAML > curation JSON
            merged_media = {
                "status": str(ym.get("status") or raw_media.get("status") or "pending_fetch"),
                "image_url": ym.get("image_url") or raw_media.get("image_url"),
                "source_page_url": ym.get("source_page_url") or raw_media.get("source_page_url"),
                "archive_id": ym.get("archive_id") or raw_media.get("archive_id"),
                "credit": ym.get("credit") or raw_media.get("credit"),
                "license": ym.get("license") or raw_media.get("license"),
                "caption": str(ym.get("caption") or raw_media.get("caption") or ""),
                "search_keywords": list(raw_media.get("search_keywords") or ym.get("search_keywords") or []),
                "candidates": list(ym.get("candidates") or raw_media.get("candidates") or [])[:5],
            }
            photo_stats[merged_media["status"]] += 1

            raw_step_theaters = [str(t) for t in (st.get("theaters") or []) if t]
            step_canonical_theaters = set()

            def _normalize_ev(ev: Dict[str, Any], is_tier3: bool) -> Dict[str, Any]:
                ev_id = str(ev.get("event_id") or "")
                we = period_wiki_events.get(ev_id) or {}
                cat = str(ev.get("category") or ev.get("cat") or we.get("category") or "일반")
                title = str(ev.get("title") or ev.get("raw_title") or ev.get("original_title") or we.get("title") or ev_id)
                short_title = str(ev.get("short_title") or title)
                date_str = str(ev.get("date") or we.get("start_date") or "")
                # Prefix MM-DD on accordion short_title if not already present
                if not is_tier3 and re.match(r"^\d{4}-(\d{2}-\d{2})$", date_str):
                    mmdd = date_str[5:10]
                    if not short_title.startswith(mmdd):
                        short_title = f"{mmdd} · {short_title}"
                summary = str(ev.get("summary") or ev.get("narrative_summary") or we.get("result") or "")
                linked_issues = list(ev.get("linked_issues") or we.get("linked_issues") or [])
                for iid in linked_issues:
                    period_issue_ids.add(iid)

                theater_blob = " ".join([
                    str(ev.get("theater") or ""),
                    str(we.get("date_region") or ""),
                    title,
                    summary[:120],
                ])
                ev_theaters = infer_canonical_theaters(theater_blob, raw_step_theaters)
                for th in ev_theaters:
                    step_canonical_theaters.add(th)
                    period_theaters_set.add(th)

                tb_links = we.get("track_b_links") or backlinks_a_to_b.get(ev_id, [])
                return {
                    "event_id": ev_id,
                    "date": date_str,
                    "importance": int(ev.get("importance") or (3 if is_tier3 else 1)),
                    "category": cat,
                    "theater": str(ev.get("theater") or ev_theaters[0]),
                    "theaters": ev_theaters,
                    "title": title,
                    "short_title": short_title,
                    "summary": summary,
                    "anchor": str(ev.get("anchor") or we.get("anchor") or ""),
                    "origin_part": str(ev.get("origin_part") or we.get("origin_part") or doc_id),
                    "linked_issues": linked_issues,
                    "has_unverified_sources": bool(ev.get("has_unverified_sources", False)),
                    "merged_event_ids": list(ev.get("merged_event_ids") or []),
                    "split_note": str(ev.get("split_note") or ""),
                    "track_b_count": len(tb_links),
                }

            norm_t3 = [_normalize_ev(ev, True) for ev in (st.get("featured_tier3") or [])]
            norm_t12 = [_normalize_ev(ev, False) for ev in (st.get("accordion_tier12") or [])]
            t3_cnt += len(norm_t3)
            for ev in norm_t12:
                if ev["importance"] >= 2:
                    t2_cnt += 1
                else:
                    t1_cnt += 1
            for ev in norm_t3 + norm_t12:
                merged_cnt += len([m for m in ev["merged_event_ids"] if m != ev["event_id"]])
            merged_cnt += len(st.get("merged_duplicates") or [])

            date_range = str(st.get("date_range") or f"{st.get('start_date', '')} ~ {st.get('end_date', '')}").strip(" ~")
            step_obj = {
                "step_id": sid,
                "date_badge": str(st.get("date_badge") or sid),
                "date_range": date_range,
                "start_date": str(st.get("start_date") or ""),
                "end_date": str(st.get("end_date") or ""),
                "spine_title": str(st.get("spine_title") or ""),
                "headline": str(st.get("headline") or ""),
                "theaters": raw_step_theaters,
                "canonical_theaters": sorted(step_canonical_theaters) if step_canonical_theaters else ["글로벌·기타"],
                "media": merged_media,
                "featured_tier3": norm_t3,
                "accordion_tier12": norm_t12,
                "merged_duplicates": list(st.get("merged_duplicates") or []),
            }
            normalized_steps.append(step_obj)
            compact_steps_index.append(
                {
                    "period_key": period_key,
                    "step_id": sid,
                    "date_badge": step_obj["date_badge"],
                    "spine_title": step_obj["spine_title"],
                    "photo_status": merged_media["status"],
                    "tier3_count": len(norm_t3),
                    "tier12_count": len(norm_t12),
                }
            )

        period_issues_lookup = {iid: issues_by_id[iid] for iid in sorted(period_issue_ids) if iid in issues_by_id}
        period_supplements = {
            iid: supplements_by_issue[iid]
            for iid in sorted(period_issue_ids)
            if iid in supplements_by_issue
        }
        # Also include any supplement whose target_doc belongs to this period (e.g. PRE-02/03/04 -> PROLOGUE)
        for iid, srec in supplements_by_issue.items():
            if srec.get("target_doc") in source_doc_ids and iid not in period_supplements:
                period_supplements[iid] = srec
        period_title = _default_period_title(period_key, raw)
        period_summary = str(raw.get("month_summary") or "")
        total_src_ev = len(period_wiki_events) or (t3_cnt + t2_cnt + t1_cnt + merged_cnt)

        period_bundle = {
            "schema_version": "timeline_web_v2.1",
            "period_key": period_key,
            "doc_id": doc_id,
            "kind": kind,
            "year": year_val,
            "month": month_val,
            "label": label_short,
            "title": period_title,
            "summary": period_summary,
            "source_doc_path": str(raw.get("doc_path") or raw.get("source_doc_path") or ""),
            "source_digest_sha256": str(raw.get("source_digest_sha256") or ""),
            "theaters": sorted(period_theaters_set),
            "stats": {
                "steps": len(normalized_steps),
                "total_events": total_src_ev,
                "tier3": t3_cnt,
                "tier2": t2_cnt,
                "tier1": t1_cnt,
                "merged": merged_cnt,
                "track_b_linked_events": sum(1 for e in period_wiki_events.values() if e.get("track_b_links")),
            },
            "steps": normalized_steps,
            "wiki_events": period_wiki_events,
            "wiki_sources": period_wiki_sources,
            "issues_lookup": period_issues_lookup,
            "supplements_by_issue": period_supplements,
        }

        if not check_only:
            (periods_dir / f"{period_key}.json").write_text(
                json.dumps(period_bundle, ensure_ascii=False, separators=(",", ":")),
                encoding="utf-8",
            )

        total_events_built += total_src_ev
        total_steps_built += len(normalized_steps)

        manifest_periods.append(
            {
                "period_key": period_key,
                "doc_id": doc_id,
                "kind": kind,
                "year": year_val,
                "month": month_val,
                "label": label_short,
                "title": period_title,
                "steps": len(normalized_steps),
                "total_events": total_src_ev,
                "tier3": t3_cnt,
                "file": f"./data/periods/{period_key}.json",
            }
        )

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    manifest = {
        "generated_at": now_iso,
        "schema_version": "timeline_manifest_v2.1",
        "default_period": "1936-06",
        "years": [str(y) for y in range(1936, 1946)],
        "canonical_theaters": [b for b, _ in THEATER_KEYWORDS] + ["글로벌·기타"],
        "summary": {
            "total_periods": len(manifest_periods),
            "total_steps": total_steps_built,
            "total_events": total_events_built,
            "photos_verified": photo_stats.get("verified", 0),
            "photos_auto_fetched": photo_stats.get("auto_fetched", 0),
            "photos_pending": photo_stats.get("pending_fetch", 0),
            "track_a_events_with_b_refs": backlinks_data.get("stats", {}).get("track_a_events_with_b_refs", 0),
            "track_b_docs_linked": backlinks_data.get("stats", {}).get("track_b_docs_referenced_by_a", 0),
        },
        "periods": manifest_periods,
    }

    if not check_only:
        (dist_tl_dir / "data" / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        # Keep dist_data/timeline_steps.json synced as repository-level lightweight index
        (root / "dist_data" / "timeline_steps.json").write_text(
            json.dumps(
                {
                    "generated_at": now_iso,
                    "summary": manifest["summary"],
                    "steps": compact_steps_index,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    # Verify built files when present
    if dist_tl_dir.exists() and (dist_tl_dir / "data" / "manifest.json").exists():
        for rel in ("index.html", "styles.css", "app.js", "data/manifest.json"):
            if not (dist_tl_dir / rel).exists():
                raise FileNotFoundError(f"Built timeline dist missing: {dist_tl_dir / rel}")
        built_period_files = list((dist_tl_dir / "data" / "periods").glob("*.json"))
        if len(built_period_files) != len(manifest_periods):
            raise ValueError(
                f"Timeline period bundle mismatch: {len(built_period_files)} != {len(manifest_periods)}"
            )

    return {
        "periods": len(manifest_periods),
        "steps": total_steps_built,
        "events": total_events_built,
        "photos_verified": photo_stats.get("verified", 0),
        "photos_auto_fetched": photo_stats.get("auto_fetched", 0),
        "photos_pending": photo_stats.get("pending_fetch", 0),
        "built": not check_only,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Build WW2_Archive interactive timeline (GitHub Pages ready)")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    parser.add_argument("--out-dir", default=None)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--no-backlinks", action="store_true")
    args = parser.parse_args(argv)

    res = build_timeline_site(
        repo_root=Path(args.repo_root).resolve(),
        out_dir=Path(args.out_dir).resolve() if args.out_dir else None,
        check_only=args.check,
        refresh_backlinks=not args.no_backlinks,
    )
    print(
        f"[TIMELINE BUILD PASS] periods={res['periods']} | steps={res['steps']} | "
        f"events={res['events']:,} | photos(verified={res['photos_verified']}, "
        f"auto_fetched={res['photos_auto_fetched']}, pending={res['photos_pending']}) | built={res['built']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
