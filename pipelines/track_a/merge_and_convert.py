#!/usr/bin/env python3
"""Track A (125 documents: PRE-01~04, 1936-01~1945-12, POST-01) lossless merger & converter.

Inherits Colab WW2_Archive_Pipeline_A_Merger_v1.3.ipynb specifications:
- XML-level lossless .docx -> Markdown conversion (preserving Google Docs <w:sdt> dropdowns)
- Auto-warns & excludes empty stub files (< 1KB, _empty_stub_* prefix, or 0 plain text)
- Consolidates 3 bottom verification blocks preserving P1-S1 / P2-S1 part prefixes
- Injects deterministic HTML event anchors (<a id="evt-YYYY-MM-DD-NN"></a>)
- Unified SHA-256 hash on cleaned_markdown + digest_sha256
- Syncs issue statuses against issues/master_issues_all.json (merged 3-workbook SSOT)
- Enforces hard gate on ALL 125 documents:
    split_retention_pct == 100.0, body_retention_pct == 100.0, orphan_lines_count == 0
- On any CHECK_REQUIRED: does NOT arbitrarily alter content; reports offending part & line numbers
- On 125/125 PASS: exports yearly ZIPs (ai_digest_1936.zip ~ ai_digest_1945.zip, ai_digest_pre_post.zip)
  into _exports_for_notebook/.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from pipelines.common.audit import build_structured_sources_and_issues
from pipelines.common.control_loader import load_master_control_issues_combined
from pipelines.common.docx_converter import convert_docx_to_markdown, extract_raw_docx_plain_text
from pipelines.common.markdown_utils import (
    PART_PATTERN,
    PIPELINE_VERSION,
    SHA256_BASIS,
    build_markdown_table,
    check_table_column_consistency,
    clean_gdocs_markdown,
    demote_headings_if_h1_present,
    expand_source_ids,
    format_yaml_frontmatter,
    norm_char_count,
    parse_meta_block,
    parse_verification_block,
    sha256_short,
    split_doc_sections,
    strip_md_bold,
)
from pipelines.common.paths import REPO_ROOT, ensure_workspace_dirs

MIN_DOCX_BYTES = 1024
TRACK_B_REF_RE = re.compile(r"\[참조:\s*([A-Z]{2})_(\d{2}-[a-z0-9\-]+)\]", re.IGNORECASE)

PRE_POST_CODE_MAP = {
    "00_prewar_01": ("PRE-01", "00_prewar_background", "prewar"),
    "00_prewar_02": ("PRE-02", "00_prewar_background", "prewar"),
    "00_prewar_03": ("PRE-03", "00_prewar_background", "prewar"),
    "00_prewar_04": ("PRE-04", "00_prewar_background", "prewar"),
    "99_postwar_01": ("POST-01", "99_postwar_settlement", "postwar"),
}

_PERIOD_HEADING_RE = re.compile(
    r"^#{1,3}\s*\*{0,2}(?:\[\s*\d{4}-\d{2}-\d{2}|\d{4}-\d{2}-\d{2}\s*[~–\-]|.*조사\s*단위\s*:|.*제\d+주간|.*주간\s*분할|0\.\s*\d{4}년)",
    re.IGNORECASE,
)

_CATEGORY_HEADING_RE = re.compile(
    r"^#{1,4}\s*\*{0,2}(?:10|[1-9])\.\s*(?:군사|외교|정부|경제|군수|과학|민간|점령|정보|기타|정치|사회|전략)",
    re.IGNORECASE,
)

_NUMBERED_CAT_FALLBACK_RE = re.compile(r"^#{1,4}\s*\*{0,2}(?:10|[1-9])\.\s+.+")

_KNOWN_FIELD_NAMES = (
    r"날짜·지역|날짜|일시·지역|사건명|배경 및 원인|전개 및 수단|결과|"
    r"관련 주체·지휘관|군사 사건 기재 요소|출처 식별"
)
_FIELD_RE = re.compile(r"^\s*[-*]\s+\*\*([^*:]+?):?\*\*:?\s*(.*)$")
_KNOWN_BOLD_WRAP_FIELD_RE = re.compile(
    rf"^\s*[-*]\s+\*\*({_KNOWN_FIELD_NAMES})\s*:\s*(.*)$"
)
_PLAIN_FIELD_RE = re.compile(
    rf"^\s*[-*]\s+({_KNOWN_FIELD_NAMES})\s*:\s*(.*)$"
)
_INLINE_BOLD_FIELD_RE = re.compile(
    rf"^\s*\*\*({_KNOWN_FIELD_NAMES}):?\*\*:?\s*(.*)$"
)


def _slugify_event_anchor(doc_id: str, date_str: str, idx: int) -> str:
    d = re.sub(r"[^0-9\-]", "", date_str or "")[:10]
    if not d:
        d = doc_id
    return f"evt-{d}-{idx:02d}"


def _extract_first_date(text: str) -> str:
    m = re.search(r"(\d{4}-\d{2}-\d{2})", text or "")
    return m.group(1) if m else ""


def _resolve_doc_identity(subfolder: str, base_stem: str) -> Tuple[str, str, str]:
    """Map raw (subfolder, base_stem) -> (doc_code, content_subdir, data_subdir)."""
    if re.match(r"^\d{4}-\d{2}$", base_stem):
        year = base_stem[:4]
        return base_stem, year, year
    low = base_stem.lower()
    for prefix, triple in PRE_POST_CODE_MAP.items():
        if low.startswith(prefix):
            return triple
    if subfolder == "00_prewar_background":
        return base_stem, "00_prewar_background", "prewar"
    if subfolder == "99_postwar_settlement":
        return base_stem, "99_postwar_settlement", "postwar"
    return base_stem, subfolder, subfolder


def _doc_sort_key(doc_code: str) -> Tuple[int, str]:
    if doc_code.startswith("PRE-"):
        return (0, doc_code)
    if re.match(r"^\d{4}-\d{2}$", doc_code):
        return (1, doc_code)
    if doc_code.startswith("POST-"):
        return (2, doc_code)
    return (3, doc_code)


def discover_and_group_track_a(input_dir: Path) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Scan _inputs/track_a_raw/, warn & skip empty stubs, and group into 125 canonical docs."""
    skipped_stubs: List[Dict[str, Any]] = []
    grouped: Dict[Tuple[str, str, str], List[Dict[str, Any]]] = defaultdict(list)

    all_docx = sorted(p for p in input_dir.rglob("*.docx") if not p.name.startswith("~$"))
    for p in all_docx:
        sz = p.stat().st_size
        rel = p.relative_to(input_dir).as_posix()

        # 1) Size < 1KB stub check
        if sz < MIN_DOCX_BYTES:
            skipped_stubs.append({"file": rel, "bytes": sz, "reason": f"size < {MIN_DOCX_BYTES}B"})
            continue

        # 2) Explicit _empty_stub_ prefix check
        if p.stem.lower().startswith("_empty_stub"):
            skipped_stubs.append({"file": rel, "bytes": sz, "reason": "explicit _empty_stub_ prefix"})
            continue

        # 3) Zero-text stub check (Google Docs empty export can still be 6KB+ due to styles XML)
        plain_txt = extract_raw_docx_plain_text(p)
        if norm_char_count(plain_txt) == 0:
            skipped_stubs.append({"file": rel, "bytes": sz, "reason": "empty document text (0 content chars)"})
            continue

        subfolder = p.parent.name
        stem = p.stem.strip()
        m = PART_PATTERN.match(stem)
        if m:
            base_stem = m.group("base").strip()
            part_num = int(m.group("part"))
        else:
            base_stem = stem
            part_num = 0

        doc_code, content_subdir, data_subdir = _resolve_doc_identity(subfolder, base_stem)
        grouped[(doc_code, content_subdir, data_subdir)].append(
            {
                "title": stem,
                "base_stem": base_stem,
                "part_num": part_num,
                "path": str(p),
                "rel_path": rel,
                "bytes": sz,
                "plain_chars": norm_char_count(plain_txt),
                "modifiedTime": datetime.fromtimestamp(p.stat().st_mtime, tz=timezone.utc).strftime(
                    "%Y-%m-%dT%H:%M:%SZ"
                ),
            }
        )

    doc_plan: List[Dict[str, Any]] = []
    for (doc_code, content_subdir, data_subdir) in sorted(grouped.keys(), key=lambda x: _doc_sort_key(x[0])):
        parts = sorted(grouped[(doc_code, content_subdir, data_subdir)], key=lambda x: (x["part_num"], x["title"]))
        doc_plan.append(
            {
                "doc_id": doc_code,
                "content_subdir": content_subdir,
                "data_subdir": data_subdir,
                "is_monthly": bool(re.match(r"^\d{4}-\d{2}$", doc_code)),
                "parts": parts,
            }
        )
    return doc_plan, skipped_stubs


def parse_monthly_track_a_body(
    doc_id: str,
    body_segments: List[Dict[str, Any]],
    anchor_style: str = "html_tag",
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], str]:
    """Parse monthly Track A body across variable heading depths (1936~1945) with 0 orphan loss."""
    lines: List[str] = []
    line_origins: List[Dict[str, Any]] = []
    part_line_nums: List[int] = []

    for seg_idx, seg in enumerate(body_segments):
        bt = seg["body_text"]
        if not bt:
            continue
        if seg_idx > 0 and lines:
            lines.append("")
            line_origins.append(seg["origin"])
            part_line_nums.append(0)
        for p_lno, ln in enumerate(bt.split("\n"), start=1):
            lines.append(ln)
            line_origins.append(seg["origin"])
            part_line_nums.append(p_lno)

    periods: List[Dict[str, Any]] = []
    current_period: Optional[Dict[str, Any]] = None
    current_cat: Optional[Dict[str, Any]] = None
    current_event: Optional[Dict[str, Any]] = None
    orphan_lines: List[Dict[str, Any]] = []
    event_start_line_map: Dict[int, Dict[str, Any]] = {}
    heading_level_override: Dict[int, str] = {}
    event_counter = 0

    def finalize_event() -> None:
        nonlocal current_event
        if current_event is not None and current_cat is not None:
            current_cat["events"].append(current_event)
            current_event = None

    def ensure_period(default_title: str) -> Dict[str, Any]:
        nonlocal current_period
        if current_period is None:
            current_period = {
                "period_header": default_title,
                "start_date": "",
                "end_date": "",
                "intro_notes": [],
                "categories": [],
            }
            periods.append(current_period)
        return current_period

    for idx, line in enumerate(lines):
        s = line.strip()
        if not s:
            continue

        is_heading = bool(re.match(r"^#{1,5}\s+", s))
        if is_heading:
            # 1) Period heading (e.g. `# [1936-01-01 ~ 1936-01-07]`, `## [1945-05-01 ~ 1945-05-07]`, `# 0. 1936년 1월 개시 시점 배경 연결`)
            if _PERIOD_HEADING_RE.match(s):
                finalize_event()
                header_clean = strip_md_bold(re.sub(r"^#{1,5}\s+", "", s))
                dates = re.findall(r"\d{4}-\d{2}-\d{2}", header_clean)
                current_period = {
                    "period_header": header_clean,
                    "start_date": dates[0] if len(dates) >= 1 else "",
                    "end_date": dates[1] if len(dates) >= 2 else (dates[0] if dates else ""),
                    "intro_notes": [],
                    "categories": [],
                }
                periods.append(current_period)
                current_cat = None
                heading_level_override[idx] = f"## {header_clean}"
                continue

            # 2) Category heading (1~10 standard categories at H1, H2, H3, or H4)
            if _CATEGORY_HEADING_RE.match(s) or (current_period is not None and _NUMBERED_CAT_FALLBACK_RE.match(s)):
                finalize_event()
                ensure_period(f"[{doc_id}] 기본 구간")
                cat_clean = strip_md_bold(re.sub(r"^#{1,5}\s+", "", s))
                current_cat = {"category": cat_clean, "events": []}
                current_period["categories"].append(current_cat)
                heading_level_override[idx] = f"### {cat_clean}"
                continue

            # 3) Other sub-headings inside a period or doc intro (e.g. `## 0. 선행사건 연결`, `### 주간 요약`, `## 파트 구분`)
            sub_clean = strip_md_bold(re.sub(r"^#{1,5}\s+", "", s))
            if current_event is not None:
                # Attach sub-heading cleanly to active event or treat as period transition if it contains dates
                if re.search(r"\d{4}-\d{2}-\d{2}", sub_clean):
                    finalize_event()
                    dates = re.findall(r"\d{4}-\d{2}-\d{2}", sub_clean)
                    current_period = {
                        "period_header": sub_clean,
                        "start_date": dates[0],
                        "end_date": dates[1] if len(dates) >= 2 else dates[0],
                        "intro_notes": [],
                        "categories": [],
                    }
                    periods.append(current_period)
                    current_cat = None
                    heading_level_override[idx] = f"## {sub_clean}"
                else:
                    current_event.setdefault("extra_lines", []).append(s)
                    heading_level_override[idx] = f"#### {sub_clean}"
            else:
                per = ensure_period(f"[{doc_id}] 서두 및 개요")
                per["intro_notes"].append(sub_clean)
                heading_level_override[idx] = f"### {sub_clean}"
            continue

        # 4) Structured event field bullet
        bold_wrapped_val = False
        fm = _FIELD_RE.match(line)
        if not fm:
            fm = _KNOWN_BOLD_WRAP_FIELD_RE.match(line)
            if fm:
                bold_wrapped_val = True
        if not fm:
            fm = _PLAIN_FIELD_RE.match(line) or _INLINE_BOLD_FIELD_RE.match(line)
        if fm:
            key = fm.group(1).strip().rstrip(":")
            val = fm.group(2).strip()
            if bold_wrapped_val and val and not val.startswith("**"):
                val = f"**{val}"

            is_new_event_key = key in ("날짜·지역", "날짜", "일시·지역") or key.startswith("날짜")
            if is_new_event_key:
                finalize_event()
                ensure_period(f"[{doc_id}] 기본 구간")
                if current_cat is None:
                    current_cat = {"category": "미분류", "events": []}
                    current_period["categories"].append(current_cat)

                event_counter += 1
                start_d = _extract_first_date(val) or (current_period["start_date"] if current_period else "")
                ev_id = f"EVT-{doc_id}-{event_counter:03d}"
                anchor = _slugify_event_anchor(doc_id, start_d, event_counter)
                current_event = {
                    "event_id": ev_id,
                    "anchor": f"#{anchor}",
                    "anchor_id": anchor,
                    "start_date": start_d,
                    "category": current_cat["category"],
                    "date_region": val,
                    "title": "",
                    "background": "",
                    "development": "",
                    "result": "",
                    "actors": "",
                    "military_details": "",
                    "sources": [],
                    "track_b_refs": [],
                    "origin": dict(line_origins[idx]),
                    "linked_issues": [],
                    "has_unverified_sources": False,
                    "inline_flags": [],
                    "raw_fields": {key: val},
                    "start_line_idx": idx,
                }
                event_start_line_map[idx] = current_event
            elif current_event is not None:
                # Field belonging to current event (including nested sub-bullets under 전개 및 수단!)
                current_event["raw_fields"][key] = (
                    (current_event["raw_fields"].get(key, "") + "\n" + val).strip()
                    if key in current_event["raw_fields"]
                    else val
                )
                if "사건명" in key or "제목" in key:
                    clean_title = re.sub(r"\*{2,}", "", strip_md_bold(val)).strip().rstrip(":").strip()
                    current_event["title"] = clean_title
                elif "배경" in key:
                    current_event["background"] = (current_event["background"] + " " + val).strip()
                elif "전개" in key:
                    current_event["development"] = (current_event["development"] + " " + val).strip()
                elif "결과" in key:
                    current_event["result"] = (current_event["result"] + " " + val).strip()
                elif "주체" in key or "지휘관" in key:
                    current_event["actors"] = (current_event["actors"] + " " + val).strip()
                elif "군사 사건" in key:
                    current_event["military_details"] = (current_event["military_details"] + " " + val).strip()
                elif "출처" in key:
                    expanded = expand_source_ids(val)
                    if expanded:
                        for sid in expanded:
                            if sid not in current_event["sources"]:
                                current_event["sources"].append(sid)
                    elif val:
                        current_event["sources"].append(val)
                else:
                    # Thematic sub-bullet inside event (e.g. "- **베를린 최종 함락 (05-01~06):** ...")
                    entry_txt = f"{key}: {val}" if val else key
                    current_event["development"] = (current_event["development"] + "\n" + entry_txt).strip()
            else:
                # Bullet inside period intro/background section (e.g. 0. 선행사건 교차참조) before first event
                per = ensure_period(f"[{doc_id}] 서두 및 개요")
                per["intro_notes"].append(s)

            if current_event is not None:
                for m_ref in TRACK_B_REF_RE.finditer(val):
                    ref_id = f"{m_ref.group(1).upper()}_{m_ref.group(2).lower()}"
                    if ref_id not in current_event["track_b_refs"]:
                        current_event["track_b_refs"].append(ref_id)
            continue

        # 5) Plain prose / table / continuation line
        if current_event is not None:
            current_event.setdefault("extra_lines", []).append(s)
            for m_ref in TRACK_B_REF_RE.finditer(s):
                ref_id = f"{m_ref.group(1).upper()}_{m_ref.group(2).lower()}"
                if ref_id not in current_event["track_b_refs"]:
                    current_event["track_b_refs"].append(ref_id)
        elif current_period is not None and current_cat is None:
            # Period summary / overview prose right under the period header before category 1
            current_period["intro_notes"].append(s)
        elif current_period is None and idx < 25:
            # Document-level opening note/overview right under metadata before first period
            per = ensure_period(f"[{doc_id}] 서두 및 개요")
            per["intro_notes"].append(s)
        else:
            # Truly orphaned line inside a category with no active event!
            orphan_lines.append(
                {
                    "global_line_num": idx + 1,
                    "part_line_num": part_line_nums[idx],
                    "text": s[:140],
                    "origin": dict(line_origins[idx]),
                }
            )

    finalize_event()

    # Build annotated Markdown body with deterministic HTML anchors
    annotated_lines: List[str] = []
    for idx, line in enumerate(lines):
        if anchor_style != "none" and idx in event_start_line_map:
            ev = event_start_line_map[idx]
            d_label = ev["start_date"] or doc_id
            t_label = ev["title"] or "(제목 미기재)"
            annotated_lines.append("")
            annotated_lines.append(f'<a id="{ev["anchor_id"]}"></a>')
            annotated_lines.append(f"#### [{d_label}] {t_label}")
        if idx in heading_level_override:
            annotated_lines.append(heading_level_override[idx])
        else:
            annotated_lines.append(line)

    annotated_body = re.sub(r"\n{3,}", "\n\n", "\n".join(annotated_lines)).strip()
    return periods, orphan_lines, annotated_body


def parse_narrative_track_a_body(doc_id: str, body_segments: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], str]:
    """Parse narrative PRE-01~04 / POST-01 documents into structured sections + normalized body."""
    merged_raw = "\n\n".join(seg["body_text"] for seg in body_segments if seg["body_text"])
    normalized_body = demote_headings_if_h1_present(merged_raw)

    sections: List[Dict[str, Any]] = []
    cur_sec: Optional[Dict[str, Any]] = None
    sec_idx = 0
    for ln in normalized_body.split("\n"):
        s = ln.strip()
        if not s:
            continue
        m_h = re.match(r"^(#{2,3})\s+(.+)$", s)
        if m_h:
            sec_idx += 1
            heading = strip_md_bold(m_h.group(2).strip())
            anchor_id = f"evt-{doc_id.lower()}-{sec_idx:02d}"
            cur_sec = {
                "event_id": f"EVT-{doc_id}-{sec_idx:03d}",
                "anchor": f"#{anchor_id}",
                "anchor_id": anchor_id,
                "heading": heading,
                "date": _extract_first_date(heading),
                "lines": [],
                "track_b_refs": [],
            }
            sections.append(cur_sec)
        elif cur_sec is not None:
            cur_sec["lines"].append(s)
            for m_ref in TRACK_B_REF_RE.finditer(s):
                ref_id = f"{m_ref.group(1).upper()}_{m_ref.group(2).lower()}"
                if ref_id not in cur_sec["track_b_refs"]:
                    cur_sec["track_b_refs"].append(ref_id)

    # Inject HTML anchors above H2/H3 headings in narrative docs too
    out_lines: List[str] = []
    h_i = 0
    for ln in normalized_body.split("\n"):
        if re.match(r"^(#{2,3})\s+(.+)$", ln.strip()) and h_i < len(sections):
            out_lines.append(f'<a id="{sections[h_i]["anchor_id"]}"></a>')
            h_i += 1
        out_lines.append(ln)
    return sections, "\n".join(out_lines).strip()


def _strip_md_link_urls(text: str) -> str:
    return re.sub(r"\[([^\]]+)\]\(https?://[^\)]+\)", r"\1", text or "")


def _strip_injected_event_headers(text: str) -> str:
    """Strip only our injected `<a id="evt-..."></a>` + `#### [date] title` lines for exact body retention audit."""
    out: List[str] = []
    lines = (text or "").split("\n")
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if re.match(r'^<a id="evt-[^"]+"></a>$', s):
            if i + 1 < len(lines) and lines[i + 1].strip().startswith("#### ["):
                i += 2
                continue
            i += 1
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


def process_single_track_a_doc(
    doc_spec: Dict[str, Any],
    master_issues_map: Dict[str, Dict[str, Any]],
    digest_max_result_chars: int = 160,
) -> Dict[str, Any]:
    """Losslessly convert, merge, structure, and dual-audit one Track A document."""
    doc_id = doc_spec["doc_id"]
    content_subdir = doc_spec["content_subdir"]
    data_subdir = doc_spec["data_subdir"]
    is_monthly = doc_spec["is_monthly"]
    parts = doc_spec["parts"]
    is_multipart = len(parts) > 1

    body_segments: List[Dict[str, Any]] = []
    source_entries: List[Dict[str, Any]] = []
    sources_header: Optional[List[str]] = None
    all_disc_rows: List[List[str]] = []
    disc_header: Optional[List[str]] = None
    issue_entries: List[Dict[str, Any]] = []
    all_extra_verify: List[str] = []

    raw_docx_chars = 0
    converted_md_chars = 0
    input_full_chars = 0
    post_split_chars = 0
    input_body_chars = 0
    input_sources_count = 0
    input_disc_count = 0
    input_issues_count = 0

    part_meta_list: List[Dict[str, Any]] = []
    cleaned_parts: List[str] = []
    last_mod_candidates: List[str] = []
    title_candidates: List[str] = []

    for p_idx, p in enumerate(parts, start=1):
        docx_path = Path(p["path"])
        raw_plain = extract_raw_docx_plain_text(docx_path)
        raw_md = convert_docx_to_markdown(docx_path, preserve_emphasis=True, include_links=True)
        cleaned = clean_gdocs_markdown(raw_md)
        cleaned_parts.append(cleaned)

        raw_docx_chars += norm_char_count(raw_plain)
        converted_md_chars += norm_char_count(_strip_md_link_urls(cleaned))
        unified_sha = sha256_short(cleaned)
        input_full_chars += norm_char_count(cleaned)

        meta_txt, body_txt, verify_txt = split_doc_sections(cleaned)
        post_split_chars += (
            norm_char_count(meta_txt) + norm_char_count(body_txt) + norm_char_count(verify_txt)
        )

        m_info = parse_meta_block(meta_txt)
        if m_info.get("title"):
            title_candidates.append(m_info["title"])
        doc_last_mod = m_info["last_modified"] or p["modifiedTime"][:10]
        if doc_last_mod:
            last_mod_candidates.append(doc_last_mod)

        origin = {"part_title": p["title"], "rel_path": p["rel_path"], "drive_url": ""}
        part_meta_list.append(
            {
                "title": p["title"],
                "doc_last_modified": doc_last_mod,
                "sha256": unified_sha,
            }
        )

        body_segments.append({"body_text": body_txt, "origin": origin})
        input_body_chars += norm_char_count(body_txt)

        part_num = p.get("part_num") or p_idx
        part_prefix = f"P{part_num}-" if is_multipart else ""
        v = parse_verification_block(verify_txt, part_prefix=part_prefix)

        if v["sources_header"] and sources_header is None:
            sources_header = v["sources_header"]
        for row in v["sources_rows"]:
            source_entries.append({"row": row, "origin": origin})
        input_sources_count += len(v["sources_rows"])

        if v["discrepancies_header"] and disc_header is None:
            disc_header = v["discrepancies_header"]
        all_disc_rows.extend(v["discrepancies_rows"])
        input_disc_count += len(v["discrepancies_rows"])

        for iline in v["issues_lines"]:
            issue_entries.append({"line": iline, "origin": origin})
        input_issues_count += len(v["issues_lines"])

        all_extra_verify.extend(v["extra_notes"])

    merged_body_raw = "\n\n".join(s["body_text"] for s in body_segments if s["body_text"])

    narrative_sections: List[Dict[str, Any]] = []
    if is_monthly:
        periods, orphan_lines, annotated_body = parse_monthly_track_a_body(doc_id, body_segments, anchor_style="html_tag")
    else:
        periods = []
        orphan_lines = []
        narrative_sections, annotated_body = parse_narrative_track_a_body(doc_id, body_segments)

    all_events = [ev for per in periods for cat in per["categories"] for ev in cat["events"]]
    structured_sources, structured_issues, doc_inline_flags, sync_mismatches = build_structured_sources_and_issues(
        doc_id, "A", sources_header, source_entries, issue_entries, all_events, master_issues_map
    )

    all_issue_ids = sorted(set(iss["issue_id"] for iss in structured_issues))
    unverified_sources_cnt = sum(1 for s in structured_sources if s["needs_review"])
    open_issues_cnt = sum(1 for iss in structured_issues if iss["status"] == "open")
    source_last_modified = max(last_mod_candidates) if last_mod_candidates else ""
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    doc_sha256 = sha256_short("\n\n".join(cleaned_parts))

    fm_dict = {
        "doc_id": doc_id,
        "track": "A",
        "subfolder": content_subdir,
        "parts_merged": len(parts),
        "source_last_modified": source_last_modified,
        "event_count": len(all_events) if is_monthly else len(narrative_sections),
        "source_count": len(structured_sources),
        "unverified_source_count": unverified_sources_cnt,
        "discrepancy_count": len(all_disc_rows),
        "issue_ids": all_issue_ids,
        "open_issue_count": open_issues_cnt,
        "source_parts": part_meta_list,
        "sha256": doc_sha256,
        "sha256_basis": SHA256_BASIS,
        "pipeline_version": PIPELINE_VERSION,
        "generated_at": now_iso,
    }
    frontmatter = format_yaml_frontmatter(fm_dict)

    verify_md_parts = ["\n---\n\n## 공통 하단 검증 블록 (전 파트 통합)"]
    if source_entries:
        verify_md_parts.append("\n### [출처 및 사료 검증]\n")
        verify_md_parts.append(build_markdown_table(sources_header, [e["row"] for e in source_entries]))
    if all_disc_rows:
        verify_md_parts.append("\n### [수치·사료 불일치 분석]\n")
        verify_md_parts.append(build_markdown_table(disc_header, all_disc_rows))
    if issue_entries:
        verify_md_parts.append("\n### [미해결 과제 및 검증 필요 항목]\n")
        verify_md_parts.append("\n".join(e["line"] for e in issue_entries))
    if all_extra_verify:
        verify_md_parts.append("\n### [기타 보존 검증 노트]\n")
        verify_md_parts.append("\n".join(all_extra_verify))

    verify_md_final = "\n".join(verify_md_parts).strip()
    display_title = title_candidates[0] if (title_candidates and not is_monthly) else f"{doc_id} 통합 정본"
    merged_md = f"{frontmatter}\n\n# {display_title}\n\n{annotated_body}\n\n{verify_md_final}\n"

    # Build lightweight ai_digest JSON for Gemini Notebook event extraction
    digest_periods: List[Dict[str, Any]] = []
    if is_monthly:
        for p_idx, per in enumerate(periods, start=1):
            flat_events = []
            for cat in per["categories"]:
                cat_short = re.sub(r"^\d+\.\s*", "", cat["category"]).strip()
                for ev in cat["events"]:
                    res_txt = re.sub(
                        r"\s*\[P?\d*-?S\d+(?:[~\-,;\s]+(?:P?\d*-?)?S?\d+)*\]\.?", "", ev["result"]
                    ).strip()
                    if digest_max_result_chars > 0 and len(res_txt) > digest_max_result_chars:
                        res_txt = res_txt[:digest_max_result_chars].rstrip() + "…"
                    flat_events.append(
                        {
                            "event_id": ev["event_id"],
                            "date": ev["start_date"] or ev["date_region"][:10],
                            "anchor": ev["anchor"],
                            "cat": cat_short,
                            "title": ev["title"],
                            "result": res_txt,
                            "origin_part": ev["origin"]["part_title"],
                            "linked_issues": ev["linked_issues"],
                        }
                    )
            if not flat_events:
                continue
            flat_events.sort(key=lambda x: (x["date"], x["event_id"]))
            p_range = f"{per['start_date']} ~ {per['end_date']}" if per["start_date"] else per["period_header"][:60]
            digest_periods.append(
                {
                    "step_hint": f"{doc_id}-W{p_idx}",
                    "range": p_range,
                    "start_date": per["start_date"],
                    "end_date": per["end_date"],
                    "count": len(flat_events),
                    "events": flat_events,
                }
            )
    else:
        flat_sections = []
        for sec in narrative_sections:
            summary = " ".join(sec["lines"][:2])
            if digest_max_result_chars > 0 and len(summary) > digest_max_result_chars:
                summary = summary[:digest_max_result_chars].rstrip() + "…"
            flat_sections.append(
                {
                    "event_id": sec["event_id"],
                    "date": sec["date"] or doc_id,
                    "anchor": sec["anchor"],
                    "cat": "선행/후속 배경" if data_subdir == "prewar" else "전후 청산",
                    "title": sec["heading"],
                    "result": summary,
                    "origin_part": parts[0]["title"],
                    "linked_issues": all_issue_ids,
                }
            )
        digest_periods.append(
            {
                "step_hint": f"{doc_id}-OVERVIEW",
                "range": doc_id,
                "start_date": "",
                "end_date": "",
                "count": len(flat_sections),
                "events": flat_sections,
            }
        )

    digest_payload = {
        "doc_id": doc_id,
        "doc_path": f"content/track_a_timeline/{content_subdir}/{doc_id}.md",
        "total_events": sum(p["count"] for p in digest_periods),
        "issue_ids": all_issue_ids,
        "periods": digest_periods,
    }
    digest_sha = sha256_short(json.dumps(digest_payload, ensure_ascii=False, sort_keys=True))
    ai_digest_json = {
        "pipeline_version": PIPELINE_VERSION,
        "digest_sha256": digest_sha,
        **digest_payload,
    }

    def rows_to_dicts(header: Optional[List[str]], rows: List[List[str]]) -> List[Dict[str, str]]:
        if not header:
            return []
        return [{header[i]: (r[i] if i < len(r) else "") for i in range(len(header))} for r in rows]

    full_json = {
        "meta": {**fm_dict, "digest_sha256": digest_sha},
        "title": display_title,
        "periods": periods,
        "narrative_sections": narrative_sections,
        "orphan_lines": orphan_lines,
        "verification": {
            "sources": structured_sources,
            "discrepancies": rows_to_dicts(disc_header, all_disc_rows),
            "issues": structured_issues,
            "inline_flags": doc_inline_flags,
            "sync_mismatches": sync_mismatches,
            "extra_notes": all_extra_verify,
        },
    }

    # Dual integrity audit
    docx_ret_pct = round(converted_md_chars / raw_docx_chars * 100.0, 3) if raw_docx_chars else 100.0
    split_ret_pct = round(post_split_chars / input_full_chars * 100.0, 3) if input_full_chars else 100.0
    output_body_chars = norm_char_count(_strip_injected_event_headers(annotated_body))
    body_ret_pct = round(output_body_chars / input_body_chars * 100.0, 3) if input_body_chars else 100.0
    tbl_mm = check_table_column_consistency(merged_md)

    warnings: List[str] = []
    status = "PASS"
    if docx_ret_pct < 100.0:
        status = "CHECK_REQUIRED"
        warnings.append(f"DOCX->MD 보존율 미달: {docx_ret_pct}%")
    if split_ret_pct != 100.0:
        status = "CHECK_REQUIRED"
        warnings.append(f"구역 분리 보존율 불일치: {split_ret_pct}%")
    if body_ret_pct != 100.0:
        status = "CHECK_REQUIRED"
        warnings.append(f"본문 보존율 불일치: {body_ret_pct}%")
    if len(tbl_mm) > 0:
        status = "CHECK_REQUIRED"
        warnings.append(f"표 열 수 불일치: {len(tbl_mm)}건")
    if len(orphan_lines) > 0:
        status = "CHECK_REQUIRED"
        warnings.append(f"고아 줄(orphan_lines): {len(orphan_lines)}건")
    if input_sources_count != len(structured_sources):
        status = "CHECK_REQUIRED"
        warnings.append("출처 행 수 불일치")
    if input_disc_count != len(all_disc_rows):
        status = "CHECK_REQUIRED"
        warnings.append("불일치 표 행 수 불일치")
    if input_issues_count != len(issue_entries):
        status = "CHECK_REQUIRED"
        warnings.append("이슈 항목 수 불일치")

    audit = {
        "doc_id": doc_id,
        "track": "A",
        "content_subdir": content_subdir,
        "data_subdir": data_subdir,
        "parts_count": len(parts),
        "events_parsed": digest_payload["total_events"],
        "sources_count": len(structured_sources),
        "unverified_sources": unverified_sources_cnt,
        "discrepancies_count": len(all_disc_rows),
        "issues_count": len(structured_issues),
        "open_issues": open_issues_cnt,
        "docx_retention_pct": docx_ret_pct,
        "split_retention_pct": split_ret_pct,
        "body_retention_pct": body_ret_pct,
        "table_column_mismatches": len(tbl_mm),
        "orphan_lines_count": len(orphan_lines),
        "orphan_details": orphan_lines[:20],
        "table_mismatch_details": tbl_mm[:10],
        "digest_chars": len(json.dumps(ai_digest_json, ensure_ascii=False)),
        "status": status,
        "warnings": warnings,
    }

    return {
        "doc_id": doc_id,
        "content_subdir": content_subdir,
        "data_subdir": data_subdir,
        "merged_md": merged_md,
        "full_json": full_json,
        "ai_digest_json": ai_digest_json,
        "audit": audit,
    }


def export_ai_digest_zips(repo_root: Path) -> List[Dict[str, Any]]:
    """Bundle ai_digest by year (ai_digest_1936.zip ~ ai_digest_1945.zip, ai_digest_pre_post.zip)."""
    digest_root = repo_root / "data" / "track_a" / "ai_digest"
    export_dir = repo_root / "_exports_for_notebook"
    export_dir.mkdir(parents=True, exist_ok=True)

    exported: List[Dict[str, Any]] = []

    # Yearly ZIPs 1936..1945
    for year in range(1936, 1946):
        y_str = str(year)
        y_dir = digest_root / y_str
        files = sorted(y_dir.glob("*_digest.json")) if y_dir.exists() else []
        zpath = export_dir / f"ai_digest_{y_str}.zip"
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in files:
                zf.write(f, arcname=f"{y_str}/{f.name}")
        exported.append({"zip": zpath.name, "files": len(files), "bytes": zpath.stat().st_size})

    # Prewar + Postwar ZIP
    pre_files = sorted((digest_root / "prewar").glob("*_digest.json")) if (digest_root / "prewar").exists() else []
    post_files = sorted((digest_root / "postwar").glob("*_digest.json")) if (digest_root / "postwar").exists() else []
    pp_zip = export_dir / "ai_digest_pre_post.zip"
    with zipfile.ZipFile(pp_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in pre_files:
            zf.write(f, arcname=f"prewar/{f.name}")
        for f in post_files:
            zf.write(f, arcname=f"postwar/{f.name}")
    exported.append({"zip": pp_zip.name, "files": len(pre_files) + len(post_files), "bytes": pp_zip.stat().st_size})

    return exported


def run_track_a_merge_and_convert(
    input_dir: str | Path = REPO_ROOT / "_inputs" / "track_a_raw",
    control_dir: str | Path = REPO_ROOT / "_inputs" / "control",
    repo_root: str | Path = REPO_ROOT,
) -> Dict[str, Any]:
    """Run full Track A (125 docs) merge, conversion, dual audit, and conditional ZIP export."""
    root = Path(repo_root)
    ensure_workspace_dirs(root)
    in_dir = Path(input_dir)
    ctrl_dir = Path(control_dir)

    # Prefer merged master_issues_all.json if generated; fallback to control_loader
    merged_issues_path = root / "issues" / "master_issues_all.json"
    if merged_issues_path.exists():
        raw_m = json.loads(merged_issues_path.read_text(encoding="utf-8"))
        master_issues_map = {it["issue_id"]: it for it in raw_m.get("issues", [])}
        sync_meta = raw_m.get("issues_summary", {})
    else:
        master_issues_map, sync_meta = load_master_control_issues_combined(ctrl_dir)

    doc_plan, skipped_stubs = discover_and_group_track_a(in_dir)
    for st in skipped_stubs:
        print(f"  [WARN] Skipped empty stub: {st['file']} ({st['bytes']}B — {st['reason']})", flush=True)

    audit_results: List[Dict[str, Any]] = []
    check_required_docs: List[Dict[str, Any]] = []

    for spec in doc_plan:
        res = process_single_track_a_doc(spec, master_issues_map=master_issues_map)
        doc_id = res["doc_id"]
        c_sub = res["content_subdir"]
        d_sub = res["data_subdir"]

        # Write canonical Markdown
        md_dir = root / "content" / "track_a_timeline" / c_sub
        md_dir.mkdir(parents=True, exist_ok=True)
        (md_dir / f"{doc_id}.md").write_text(res["merged_md"], encoding="utf-8")

        # Write full_json
        fj_dir = root / "data" / "track_a" / "full_json" / d_sub
        fj_dir.mkdir(parents=True, exist_ok=True)
        (fj_dir / f"{doc_id}.json").write_text(
            json.dumps(res["full_json"], ensure_ascii=False, indent=2), encoding="utf-8"
        )

        # Write ai_digest
        dg_dir = root / "data" / "track_a" / "ai_digest" / d_sub
        dg_dir.mkdir(parents=True, exist_ok=True)
        (dg_dir / f"{doc_id}_digest.json").write_text(
            json.dumps(res["ai_digest_json"], ensure_ascii=False, indent=2), encoding="utf-8"
        )

        audit = res["audit"]
        audit_results.append(audit)
        if audit["status"] != "PASS":
            check_required_docs.append(audit)

    pass_cnt = sum(1 for a in audit_results if a["status"] == "PASS")
    fail_cnt = len(audit_results) - pass_cnt
    all_pass = (fail_cnt == 0) and (len(audit_results) == 125)
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # Export ZIPs ONLY on 125/125 PASS
    exported_zips: List[Dict[str, Any]] = []
    if all_pass:
        exported_zips = export_ai_digest_zips(root)

    # Write reports/audit_report_track_a.json
    report_json = {
        "generated_at": now_iso,
        "pipeline_version": PIPELINE_VERSION,
        "sha256_basis": SHA256_BASIS,
        "docs_processed": len(audit_results),
        "pass_docs": pass_cnt,
        "check_required_docs": fail_cnt,
        "all_pass": all_pass,
        "skipped_empty_stubs": skipped_stubs,
        "summary": {
            "total_parts_merged": sum(a["parts_count"] for a in audit_results),
            "total_events_parsed": sum(a["events_parsed"] for a in audit_results),
            "total_sources": sum(a["sources_count"] for a in audit_results),
            "total_discrepancies": sum(a["discrepancies_count"] for a in audit_results),
            "total_issues_referenced": sum(a["issues_count"] for a in audit_results),
            "min_docx_retention_pct": min((a["docx_retention_pct"] for a in audit_results), default=100.0),
            "min_split_retention_pct": min((a["split_retention_pct"] for a in audit_results), default=100.0),
            "min_body_retention_pct": min((a["body_retention_pct"] for a in audit_results), default=100.0),
            "total_table_column_mismatches": sum(a["table_column_mismatches"] for a in audit_results),
            "total_orphan_lines": sum(a["orphan_lines_count"] for a in audit_results),
        },
        "exported_notebook_zips": exported_zips,
        "results": audit_results,
    }
    (root / "reports" / "audit_report_track_a.json").write_text(
        json.dumps(report_json, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Write reports/audit_report_track_a.md
    s = report_json["summary"]
    md_lines = [
        f"# WW2_Archive 조사 A 무결성 감사 리포트 ({now_iso})",
        "",
        "## 종합 요약",
        f"- **전체 판정:** `{'PASS' if all_pass else 'CHECK_REQUIRED'}` (처리 문서 **{len(audit_results)}/125건** · PASS **{pass_cnt}건** · CHECK_REQUIRED **{fail_cnt}건**)",
        f"- **병합 파트 수:** **{s['total_parts_merged']}개** `.docx` 파트 (빈 스텁 자동 제외 **{len(skipped_stubs)}건**)",
        f"- **추출 사건·섹션 수:** **{s['total_events_parsed']:,}건** | 출처 **{s['total_sources']:,}건** | 불일치 **{s['total_discrepancies']:,}건**",
        f"- **최저 보존율:** DOCX→MD **{s['min_docx_retention_pct']}%** · 구역 분리 **{s['min_split_retention_pct']}%** · 본문 병합 **{s['min_body_retention_pct']}%**",
        f"- **표 열 불일치:** **{s['total_table_column_mismatches']}건** | **고아 줄(orphan_lines):** **{s['total_orphan_lines']}건**",
        "",
    ]
    if skipped_stubs:
        md_lines.append("### 자동 제외된 빈 스텁 파일")
        for st in skipped_stubs:
            md_lines.append(f"- `{st['file']}` ({st['bytes']:,} bytes — {st['reason']})")
        md_lines.append("")

    if exported_zips:
        md_lines.append("### 노트북 추출용 연도별 ZIP (`_exports_for_notebook/`)")
        for z in exported_zips:
            md_lines.append(f"- `{z['zip']}` ({z['files']}개 digest, {z['bytes']:,} bytes)")
        md_lines.append("")

    md_lines.extend(
        [
            "## 문서별 상세 감사표 (125건)",
            "| 문서 ID | 하위폴더 | 파트 | 사건 | 출처 | 불일치 | 이슈 | DOCX→MD | 분리 보존율 | 본문 보존율 | 고아 줄 | 상태 | 비고 |",
            "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
        ]
    )
    for a in audit_results:
        warn_s = "; ".join(a["warnings"])
        md_lines.append(
            f"| {a['doc_id']} | {a['content_subdir']} | {a['parts_count']} | {a['events_parsed']} | "
            f"{a['sources_count']} | {a['discrepancies_count']} | {a['issues_count']} | "
            f"{a['docx_retention_pct']}% | {a['split_retention_pct']}% | {a['body_retention_pct']}% | "
            f"{a['orphan_lines_count']} | **{a['status']}** | {warn_s} |"
        )
    (root / "reports" / "audit_report_track_a.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    return {
        "report": report_json,
        "check_required_docs": check_required_docs,
        "exported_zips": exported_zips,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Track A (125 docs) lossless merger & converter")
    parser.add_argument("--input", default="_inputs/track_a_raw", help="Directory containing Track A raw .docx parts")
    parser.add_argument("--control", default="_inputs/control", help="Directory containing MASTER_CONTROL .xlsx files")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    args = parser.parse_args(argv)

    res = run_track_a_merge_and_convert(
        input_dir=args.input,
        control_dir=args.control,
        repo_root=args.repo_root,
    )
    rep = res["report"]
    s = rep["summary"]
    print(
        f"[Track A Merge] docs={rep['docs_processed']}/125 | PASS={rep['pass_docs']} | "
        f"CHECK_REQUIRED={rep['check_required_docs']} | parts={s['total_parts_merged']} | "
        f"events={s['total_events_parsed']:,} | split_min={s['min_split_retention_pct']}% | "
        f"body_min={s['min_body_retention_pct']}% | orphans={s['total_orphan_lines']}"
    )
    if res["check_required_docs"]:
        print("\n[CHECK_REQUIRED DETAILS]", file=sys.stderr)
        for a in res["check_required_docs"]:
            print(f"  - {a['doc_id']}: {a['warnings']}", file=sys.stderr)
            for od in a.get("orphan_details", [])[:5]:
                print(
                    f"      orphan part={od['origin']['part_title']} line={od['part_line_num']}: {od['text']}",
                    file=sys.stderr,
                )
        return 1

    print(f"[Track A PASS 125/125] Exported {len(res['exported_zips'])} ZIP archives to _exports_for_notebook/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
