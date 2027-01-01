#!/usr/bin/env python3
"""Google Deep Research Brief Generator & One-Click Local Launcher Builder (Stage 4).

Reads:
- issues/master_issues_all.json (filters strictly `status == "open"` / `미해결` issues)
- data/track_a/full_json/** & content/track_a_timeline/** (targeted event + verification excerpts)
- content/track_b_countries/** & data/track_b/full_json/** (targeted spec/section + verification excerpts)
- patches/applied/** (auto-marks Briefs already applied into Stage 5)

Classifies open issues into 3 priority tiers:
- T1_discrepancy_fact : Numerical conflicts, casualties/production/strength discrepancies, concrete fact/date checks (max 4/brief)
- T2_archive_media    : Archive document/catalog IDs (NARA/Bundesarchiv/IWM/Hansard/JACAR/etc.), photo & speech-video verification (max 6/brief)
- T3_bulk_unverified  : Broad/bulk unverified primary-source citation sweeps ("외부 아카이브 원문 직접 열람 제한..." etc.) (max 5/brief)

Outputs (NEVER modifies content/, web/, curated/, or media/):
- tools/briefs/{T1_discrepancy_fact, T2_archive_media, T3_bulk_unverified}/{Brief_ID}.md
- tools/briefs_manifest.json
- tools/brief_launcher.html (self-contained single-file local HTML dashboard, works via file:// without a server)
"""

from __future__ import annotations

import argparse
import html as html_lib
import json
import re
import shutil
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from pipelines.common.paths import COUNTRY_CODE_TO_SLUG, REPO_ROOT

TIER_ORDER = ("T1_discrepancy_fact", "T2_archive_media", "T3_bulk_unverified")

TIER_META: Dict[str, Dict[str, Any]] = {
    "T1_discrepancy_fact": {
        "code": "T1",
        "label": "T1 · 수치불일치·사실검증",
        "short_label": "T1 수치·사실",
        "max_batch": 4,
        "description": "병력·사상자·생산량·표결 수치 충돌 및 구체적 사실·일시 1차 검증",
    },
    "T2_archive_media": {
        "code": "T2",
        "label": "T2 · 아카이브·사진·영상검증",
        "short_label": "T2 아카이브·미디어",
        "max_batch": 6,
        "description": "NARA/Bundesarchiv/IWM/Hansard/JACAR 문서번호, 사진 ID 및 연설 영상 진위 대조",
    },
    "T3_bulk_unverified": {
        "code": "T3",
        "label": "T3 · 포괄 원문 미열람",
        "short_label": "T3 포괄 미열람",
        "max_batch": 5,
        "description": "외부 아카이브 직접 열람 제한 세션에서 작성된 파트 단위 일괄 원문 대조",
    },
}

COUNTRY_NAME_KO: Dict[str, str] = {
    "DE": "독일 (DE)",
    "FR": "프랑스 (FR)",
    "GB": "영국 (GB)",
    "US": "미국 (US)",
    "JP": "일본 (JP)",
    "IT": "이탈리아 (IT)",
    "SU": "소련 (SU)",
    "OT": "기타 주요국 (OT)",
}

# Classification patterns
_T3_BULK_PATTERNS = (
    "외부 아카이브 원문 직접 열람",
    "직접 열람이 제한된 세션",
    "직접 열람 제한 세션",
    "원문 미열람 상태",
    "2차 인용·메타데이터 확인 상태",
    "핵심 1차·공식 전사",
    "핵심 1차·2차 사료 원문 대조",
    "핵심 1차 아카이브 및 공식 전사",
    "1차 사료·아카이브 서지 원문 대조",
    "1차 사료 원문·문서번호 및 학술서",
    "1차 사료 문서번호·아카이브 URL 및 2차 문헌 페이지 검증",
    "1차 사료 원문 아카이브 식별자 및 2차 문헌 페이지 검증",
    "1차 사료 원문 대조 및 서지",
    "서지 메타데이터 확정",
    "조약·제재결의·백서 아카이브 식별자 및 2차 문헌 페이지 검증",
    "외교문서·조약 아카이브 식별자 및 2차 문헌 페이지 검증",
    "법령 관보(RGBl.) 식별자 및 2차 문헌 페이지 검증",
    "본 구간은",
)

_T2_ARCHIVE_MEDIA_PATTERNS = (
    "아카이브 사진",
    "사진 식별자",
    "카탈로그 id",
    "barch bild",
    "bundesarchiv",
    "영상 진위",
    "영상진위",
    "연설 영상",
    "뉴스릴",
    "필름",
    "아카이브 id",
    "아카이브id",
    "iwm ",
    "iwm(",
    "ecpad",
    "pathé",
    "pathe",
    "british movietone",
    "hansard",
    "wo 373",
    "london gazette",
    "관보",
    "공문",
    "nara rg",
    "jacar",
)

_T1_FACT_PATTERNS = (
    "불일치",
    " vs ",
    "수치",
    "사상자",
    "전사자",
    "생산량",
    "인도량",
    "건조량",
    "배수량",
    "병력",
    "사단",
    "전차",
    "항공기",
    "함정",
    "표결",
    "투표",
    "수출",
    "공여",
    "인원",
    "추방",
    "톤수",
    "예산",
    "매출",
    "비율",
    "손실",
    "교차검증",
    "통계",
    "규모 차이",
    "피해 집계",
)

_SRC_ID_RE = re.compile(r"\b(?:P\d+-)?S\d+(?:[~–\-](?:P\d+-)?S?\d+)?\b", re.IGNORECASE)
_PART_HINT_RE = re.compile(r"(?:part\s*|p)(\d+)", re.IGNORECASE)
_DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
_STOPWORDS = {
    "및", "등", "대한", "관련", "검증", "확인", "대조", "필요", "원문", "사료", "아카이브",
    "문헌", "페이지", "문서번호", "식별자", "미확인", "미기재", "불일치", "수치", "항목",
    "수록", "기종", "계열", "통계", "교차검증", "메타데이터", "공식", "전사", "구간",
    "part", "phase", "the", "and", "for", "with", "from",
}


def classify_dr_tier(issue: Dict[str, Any]) -> str:
    """Deterministically classify an open issue into T1_discrepancy_fact / T2_archive_media / T3_bulk_unverified."""
    itype = str(issue.get("issue_type") or "").strip()
    bgroup = str(issue.get("backlog_group") or "").strip()
    topic = str(issue.get("topic") or "").strip()
    detail = str(issue.get("detail") or "").strip()
    method = str(issue.get("method") or "").strip()

    itype_l = itype.lower()
    topic_l = topic.lower()
    blob_l = f"{topic} {detail}".lower()

    # 1. Explicit discrepancy issue type -> always T1
    if "불일치" in itype_l or bgroup == "수치불일치":
        return "T1_discrepancy_fact"

    # 2. Explicit archive / photo / video verification types -> T2
    if (
        "아카이브" in itype_l
        or "영상" in itype_l
        or bgroup == "아카이브/영상검증"
        or any(p in topic_l for p in ("아카이브 사진", "사진 식별자", "카탈로그 id", "영상", "뉴스릴", "필름"))
        or "아카이브 사진 식별자" in blob_l
        or "공식 카탈로그 id" in blob_l
    ):
        return "T2_archive_media"

    # 3. Bulk whole-part / broad unverified primary-source sweeps -> T3
    if any(p.lower() in blob_l for p in _T3_BULK_PATTERNS):
        return "T3_bulk_unverified"
    # Multi-source range sweeps like "P1-S1~S12" or "S1~S8" in 원문검증필요 -> T3
    if "원문검증" in itype_l and re.search(r"(?:P\d+-)?S\d+[~–\-]S?\d+", detail, re.IGNORECASE):
        return "T3_bulk_unverified"

    # 4. Concrete archival catalog / document-number verification -> T2
    if any(p in blob_l for p in _T2_ARCHIVE_MEDIA_PATTERNS) and not any(
        k in topic_l for k in ("생산량", "병력", "사상자", "통계", "공여", "수출", "톤수", "인원")
    ):
        return "T2_archive_media"

    # 5. Concrete factual / numerical verification -> T1
    if any(p in blob_l for p in _T1_FACT_PATTERNS):
        return "T1_discrepancy_fact"

    # 6. Fallback: if 원문검증필요 without concrete fact conflict -> T3; if method cites specific archive -> T2
    if "원문검증" in itype_l:
        return "T3_bulk_unverified"
    if any(p in method.lower() for p in ("bundesarchiv", "nara", "iwm", "hansard", "jacar", "tna", "카탈로그")):
        return "T2_archive_media"
    return "T3_bulk_unverified"


def resolve_issue_target_doc(issue: Dict[str, Any]) -> Dict[str, str]:
    """Resolve raw related_doc -> canonical doc_id, track, relative content path, and filter group."""
    raw = str(issue.get("related_doc") or "").strip()
    track = str(issue.get("track_code") or "").upper()
    if not track:
        iid = str(issue.get("issue_id") or "")
        track = "A" if iid.startswith("ISS-") else "B"

    if track == "A":
        m_pre = re.match(r"^(PRE-\d{2})", raw, re.IGNORECASE)
        m_post = re.match(r"^(POST-\d{2})", raw, re.IGNORECASE)
        m_ym = re.match(r"^(\d{4}-\d{2})", raw)
        if m_pre:
            doc_id = m_pre.group(1).upper()
            rel_md = f"content/track_a_timeline/00_prewar_background/{doc_id}.md"
            fj_rel = f"data/track_a/full_json/prewar/{doc_id}.json"
            group_key = "PRE"
            group_label = "프롤로그 (PRE)"
        elif m_post:
            doc_id = m_post.group(1).upper()
            rel_md = f"content/track_a_timeline/99_postwar_settlement/{doc_id}.md"
            fj_rel = f"data/track_a/full_json/postwar/{doc_id}.json"
            group_key = "POST"
            group_label = "에필로그 (POST)"
        elif m_ym:
            doc_id = m_ym.group(1)
            year = doc_id[:4]
            rel_md = f"content/track_a_timeline/{year}/{doc_id}.md"
            fj_rel = f"data/track_a/full_json/{year}/{doc_id}.json"
            group_key = year
            group_label = f"{year}년"
        else:
            doc_id = re.split(r"[\s(]", raw)[0] or "UNKNOWN-A"
            rel_md = f"content/track_a_timeline/{doc_id}.md"
            fj_rel = ""
            group_key = "OTHER-A"
            group_label = "기타 (조사 A)"
        return {
            "track": "A",
            "doc_id": doc_id,
            "doc_path": rel_md,
            "full_json_path": fj_rel,
            "group_key": group_key,
            "group_label": group_label,
        }

    # Track B
    m_tb = re.match(r"^(DE|FR|GB|US|JP|IT|SU|OT)_(\d{2}-[a-z0-9\-]+?)(?:_part\d+)?(?:\s|$|\()", raw, re.IGNORECASE)
    if m_tb:
        cc = m_tb.group(1).upper()
        slug = m_tb.group(2).lower()
        doc_id = f"{cc}_{slug}"
        c_slug = COUNTRY_CODE_TO_SLUG.get(cc, "other-countries")
        rel_md = f"content/track_b_countries/{c_slug}/{slug}.md"
        fj_rel = f"data/track_b/full_json/{c_slug}/{slug}.json"
        return {
            "track": "B",
            "doc_id": doc_id,
            "doc_path": rel_md,
            "full_json_path": fj_rel,
            "group_key": cc,
            "group_label": COUNTRY_NAME_KO.get(cc, cc),
        }

    doc_id = re.sub(r"_part\d+$", "", re.split(r"[\s(]", raw)[0], flags=re.IGNORECASE) or "UNKNOWN-B"
    return {
        "track": "B",
        "doc_id": doc_id,
        "doc_path": f"content/track_b_countries/{doc_id}.md",
        "full_json_path": "",
        "group_key": "OTHER-B",
        "group_label": "기타 (조사 B)",
    }


def _extract_keywords(text: str) -> List[str]:
    tokens = re.findall(r"[A-Za-z0-9가-힣]{2,}", text or "")
    out: List[str] = []
    seen: Set[str] = set()
    for t in tokens:
        tl = t.lower()
        if tl in _STOPWORDS or tl.isdigit() and len(tl) < 4:
            continue
        if tl not in seen:
            seen.add(tl)
            out.append(tl)
    return out[:28]


def _extract_part_hints(issues: Sequence[Dict[str, Any]]) -> Set[str]:
    hints: Set[str] = set()
    for iss in issues:
        blob = f"{iss.get('related_doc', '')} {iss.get('topic', '')} {iss.get('detail', '')}"
        for m in _PART_HINT_RE.finditer(blob):
            hints.add(f"P{m.group(1)}")
    return hints


def _extract_source_id_hints(issues: Sequence[Dict[str, Any]]) -> Set[str]:
    sids: Set[str] = set()
    for iss in issues:
        blob = f"{iss.get('topic', '')} {iss.get('detail', '')} {iss.get('method', '')}"
        for m in _SRC_ID_RE.finditer(blob):
            tok = m.group(0).upper()
            # Expand simple range like P1-S1~S5 or S1~S5
            rm = re.match(r"^(P\d+-)?S(\d+)[~–\-](?:P\d+-)?S?(\d+)$", tok)
            if rm:
                pref = rm.group(1) or ""
                a, b = int(rm.group(2)), int(rm.group(3))
                for n in range(a, min(b, a + 25) + 1):
                    sids.add(f"{pref}S{n}")
            else:
                sids.add(tok)
    return sids


class DocContextCache:
    """Lazy cache for Track A full_json and Track B parsed Markdown sections/tables."""

    def __init__(self, repo_root: Path):
        self.repo_root = repo_root
        self._ta_cache: Dict[str, Optional[Dict[str, Any]]] = {}
        self._tb_md_cache: Dict[str, Optional[Dict[str, Any]]] = {}

    def get_track_a_json(self, fj_rel: str) -> Optional[Dict[str, Any]]:
        if not fj_rel:
            return None
        if fj_rel not in self._ta_cache:
            p = self.repo_root / fj_rel
            self._ta_cache[fj_rel] = json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
        return self._ta_cache[fj_rel]

    def get_track_b_parsed(self, md_rel: str) -> Optional[Dict[str, Any]]:
        if not md_rel:
            return None
        if md_rel not in self._tb_md_cache:
            p = self.repo_root / md_rel
            if not p.exists():
                self._tb_md_cache[md_rel] = None
            else:
                self._tb_md_cache[md_rel] = _parse_track_b_markdown_for_excerpts(p.read_text(encoding="utf-8"))
        return self._tb_md_cache[md_rel]


def _parse_track_b_markdown_for_excerpts(md_text: str) -> Dict[str, Any]:
    """Split Track B canonical Markdown into body blocks (headings/table rows) and bottom verification tables."""
    # Strip YAML frontmatter
    body_text = re.sub(r"^---\n.*?\n---\n+", "", md_text, count=1, flags=re.DOTALL)
    lines = body_text.splitlines()

    # Locate consolidated bottom verification block
    verify_idx = len(lines)
    for i, ln in enumerate(lines):
        if re.match(r"^##\s+공통\s*하단\s*검증\s*블록", ln.strip()):
            verify_idx = i
            break

    body_lines = lines[:verify_idx]
    verify_lines = lines[verify_idx:]

    # Collect body chunks grouped by H2/H3 heading, capturing table headers + rows and key prose
    chunks: List[Dict[str, Any]] = []
    cur_heading = "(서두)"
    cur_table_header: List[str] = []
    cur_rows: List[str] = []
    cur_prose: List[str] = []

    def _flush() -> None:
        nonlocal cur_rows, cur_prose, cur_table_header
        if cur_rows or cur_prose:
            chunks.append(
                {
                    "heading": cur_heading,
                    "table_header": list(cur_table_header),
                    "table_rows": list(cur_rows),
                    "prose": list(cur_prose),
                }
            )
        cur_rows = []
        cur_prose = []
        cur_table_header = []

    i = 0
    while i < len(body_lines):
        s = body_lines[i].strip()
        if re.match(r"^#{2,3}\s+", s):
            _flush()
            cur_heading = re.sub(r"^#{2,3}\s+", "", s).strip()
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(body_lines) and re.match(r"^\|[\s:\-\|]+\|$", body_lines[i + 1].strip()):
            if cur_rows:
                _flush()
            cur_table_header = [s, body_lines[i + 1].strip()]
            i += 2
            while i < len(body_lines) and body_lines[i].strip().startswith("|"):
                cur_rows.append(body_lines[i].strip())
                i += 1
            continue
        if s and not s.startswith("<a id="):
            cur_prose.append(s)
        i += 1
    _flush()

    # Parse verification sub-tables: 출처 및 사료 검증 / 수치·사료 불일치 분석
    source_header: List[str] = []
    source_rows: List[str] = []
    disc_header: List[str] = []
    disc_rows: List[str] = []
    mode = ""
    j = 0
    while j < len(verify_lines):
        s = verify_lines[j].strip()
        if re.match(r"^#{2,4}\s+.*출처\s*및\s*사료\s*검증", s):
            mode = "sources"
            j += 1
            continue
        if re.match(r"^#{2,4}\s+.*불일치\s*분석", s):
            mode = "discrepancies"
            j += 1
            continue
        if re.match(r"^#{2,4}\s+.*미해결\s*과제", s):
            mode = "issues"
            j += 1
            continue
        if s.startswith("|") and j + 1 < len(verify_lines) and re.match(r"^\|[\s:\-\|]+\|$", verify_lines[j + 1].strip()):
            hdr = [s, verify_lines[j + 1].strip()]
            j += 2
            rows: List[str] = []
            while j < len(verify_lines) and verify_lines[j].strip().startswith("|"):
                rows.append(verify_lines[j].strip())
                j += 1
            if mode == "sources":
                if not source_header:
                    source_header = hdr
                source_rows.extend(rows)
            elif mode == "discrepancies":
                if not disc_header:
                    disc_header = hdr
                disc_rows.extend(rows)
            continue
        j += 1

    return {
        "chunks": chunks,
        "source_header": source_header,
        "source_rows": source_rows,
        "disc_header": disc_header,
        "disc_rows": disc_rows,
    }


def _score_text_match(text: str, keywords: Sequence[str], dates: Sequence[str]) -> int:
    tl = (text or "").lower()
    score = 0
    for d in dates:
        if d in tl:
            score += 4
    for kw in keywords:
        if kw in tl:
            score += 2 if len(kw) >= 3 else 1
    return score


def extract_targeted_context(
    target: Dict[str, str],
    issues: Sequence[Dict[str, Any]],
    cache: DocContextCache,
) -> Dict[str, str]:
    """Extract ONLY directly relevant body paragraphs/table rows + related sources + related discrepancies."""
    issue_ids = {str(i["issue_id"]) for i in issues}
    combined_issue_text = " ".join(
        f"{i.get('related_doc', '')} {i.get('topic', '')} {i.get('detail', '')} {i.get('method', '')}"
        for i in issues
    )
    keywords = _extract_keywords(combined_issue_text)
    dates = sorted(set(_DATE_RE.findall(combined_issue_text)))
    part_hints = _extract_part_hints(issues)
    src_hints = _extract_source_id_hints(issues)

    # ---------------- Track A ----------------
    if target["track"] == "A":
        fj = cache.get_track_a_json(target.get("full_json_path", ""))
        if not fj:
            return {
                "body_excerpt": "_해당 문서의 구조화 데이터를 찾지 못했습니다. 원문 경로를 참조하십시오._",
                "sources_excerpt": "_연결된 출처 표 없음_",
                "discrepancies_excerpt": "_연결된 불일치 분석 행 없음_",
            }

        # 1) Select directly linked or top-scored events / narrative sections
        matched_events: List[Tuple[int, Dict[str, Any]]] = []
        used_source_ids: Set[str] = set(src_hints)

        for per in fj.get("periods") or []:
            for cat in per.get("categories") or []:
                for ev in cat.get("events") or []:
                    ev_issues = set(ev.get("linked_issues") or [])
                    direct = len(ev_issues & issue_ids)
                    blob = " ".join(
                        [
                            str(ev.get("start_date") or ""),
                            str(ev.get("date_region") or ""),
                            str(ev.get("title") or ""),
                            str(ev.get("background") or ""),
                            str(ev.get("development") or "")[:300],
                            str(ev.get("result") or ""),
                        ]
                    )
                    kw_score = _score_text_match(blob, keywords, dates)
                    if direct > 0 or kw_score >= 4:
                        matched_events.append((direct * 100 + kw_score, ev))

        matched_events.sort(key=lambda x: (-x[0], x[1].get("event_id", "")))
        selected_evs = [ev for _, ev in matched_events[:4]]

        body_lines: List[str] = []
        if selected_evs:
            for ev in selected_evs:
                for sid in ev.get("sources") or []:
                    used_source_ids.add(str(sid).upper())
                body_lines.append(
                    f"#### `{ev.get('event_id')}` ({ev.get('start_date') or target['doc_id']} · {ev.get('category', '')})"
                )
                body_lines.append(f"- **사건명:** {ev.get('title', '')}")
                if ev.get("date_region"):
                    body_lines.append(f"- **날짜·지역:** {ev['date_region'][:240]}")
                if ev.get("background"):
                    body_lines.append(f"- **배경:** {ev['background'][:300]}")
                if ev.get("development"):
                    body_lines.append(f"- **전개(발췌):** {ev['development'][:380]}")
                if ev.get("result"):
                    body_lines.append(f"- **결과:** {ev['result'][:300]}")
                if ev.get("military_details"):
                    body_lines.append(f"- **군사 세부:** {ev['military_details'][:260]}")
                if ev.get("sources"):
                    body_lines.append(f"- **기재 출처 ID:** {', '.join(ev['sources'][:16])}")
                body_lines.append("")
        elif fj.get("narrative_sections"):
            scored_secs: List[Tuple[int, Dict[str, Any]]] = []
            for sec in fj["narrative_sections"]:
                blob = str(sec.get("heading") or "") + " " + " ".join(sec.get("lines") or [])[:500]
                sc = _score_text_match(blob, keywords, dates)
                scored_secs.append((sc, sec))
            scored_secs.sort(key=lambda x: -x[0])
            for _, sec in scored_secs[:3]:
                body_lines.append(f"#### `{sec.get('event_id')}` {sec.get('heading', '')}")
                excerpt_txt = "\n".join(sec.get("lines") or [])[:500]
                body_lines.append(excerpt_txt)
                body_lines.append("")

        if not body_lines:
            body_lines.append(f"_이슈 키워드와 직접 일치하는 개별 사건이 없어 `{target['doc_path']}`의 해당 구간 검증 블록을 우선 참조하십시오._")

        # 2) Related rows from verification.sources (handles Track A full_json keys: source_id, url_or_id, locator)
        ver = fj.get("verification") or {}
        all_sources = ver.get("sources") or []
        scored_src_a: List[Tuple[int, Dict[str, Any]]] = []
        for s in all_sources:
            sid = str(s.get("source_id") or s.get("id") or "").upper()
            part_match = any(sid.startswith(ph + "-") for ph in part_hints) if part_hints else False
            id_match = sid in used_source_ids or (sid.split("-")[-1] in used_source_ids)
            txt_score = _score_text_match(
                f"{s.get('title','')} {s.get('author','')} {s.get('url_or_id') or s.get('identifier','')} {s.get('locator','')}",
                keywords,
                dates,
            )
            sc = (30 if id_match else 0) + (6 if part_match else 0) + txt_score
            if sc > 0:
                scored_src_a.append((sc, s))
        scored_src_a.sort(key=lambda x: -x[0])
        rel_sources = [s for _, s in scored_src_a[:10]]
        if not rel_sources and all_sources:
            rel_sources = all_sources[:8]

        src_lines = [
            "| ID | 문서명 / 저작물 | 작성 주체 | 작성일 | URL / 식별자 | 페이지·문서번호 | 열람 상태 |",
            "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
        for s in rel_sources:
            row_vals = [
                str(s.get("source_id") or s.get("id") or ""),
                str(s.get("title") or ""),
                str(s.get("author") or ""),
                str(s.get("date") or ""),
                str(s.get("url_or_id") or s.get("identifier") or ""),
                str(s.get("locator") or s.get("location") or ""),
                str(s.get("read_status") or ""),
            ]
            clean_vals = [v.replace("|", "\\|").replace("\n", " ")[:110] for v in row_vals]
            src_lines.append("| " + " | ".join(clean_vals) + " |")
        if len(src_lines) == 2:
            src_lines = ["_관련 출처 표 행 없음_"]

        # 3) Related rows from verification.discrepancies (handles Korean or English column keys)
        def _unpack_disc_row(drow: Dict[str, Any]) -> Tuple[str, str, str]:
            item_v = drow.get("항목") or drow.get("item") or ""
            val_v = drow.get("출처별 수치") or drow.get("values_by_source") or ""
            ana_v = drow.get("analysis") or ""
            if not ana_v:
                for dk, dv in drow.items():
                    if any(tok in str(dk) for tok in ("원인", "분석", "비고")):
                        ana_v = dv
                        break
            if not (item_v or val_v or ana_v):
                vals_list = [str(v) for k, v in drow.items() if k not in ("origin", "part_prefix") and isinstance(v, str)]
                item_v = vals_list[0] if len(vals_list) > 0 else ""
                val_v = vals_list[1] if len(vals_list) > 1 else ""
                ana_v = vals_list[2] if len(vals_list) > 2 else ""
            return str(item_v), str(val_v), str(ana_v)

        all_disc = ver.get("discrepancies") or []
        scored_disc: List[Tuple[int, Tuple[str, str, str]]] = []
        for drow in all_disc:
            triple = _unpack_disc_row(drow)
            blob = " ".join(triple)
            sc = _score_text_match(blob, keywords, dates)
            if sc > 0:
                scored_disc.append((sc, triple))
        scored_disc.sort(key=lambda x: -x[0])
        rel_disc = [tr for _, tr in scored_disc[:5]]
        if not rel_disc and all_disc:
            rel_disc = [_unpack_disc_row(d) for d in all_disc[:4]]

        disc_lines = [
            "| 항목 | 출처별 수치 | 차이 원인 분석 |",
            "| :--- | :--- | :--- |",
        ]
        for triple in rel_disc:
            if not any(t.strip() for t in triple):
                continue
            clean_vals = [t.replace("|", "\\|").replace("\n", " ")[:180] for t in triple]
            disc_lines.append("| " + " | ".join(clean_vals) + " |")
        if len(disc_lines) == 2:
            disc_lines = ["_기존 불일치 분석 행 없음_"]

        return {
            "body_excerpt": "\n".join(body_lines).strip(),
            "sources_excerpt": "\n".join(src_lines).strip(),
            "discrepancies_excerpt": "\n".join(disc_lines).strip(),
        }

    # ---------------- Track B ----------------
    tb = cache.get_track_b_parsed(target.get("doc_path", ""))
    if not tb:
        return {
            "body_excerpt": f"_문서 `{target['doc_path']}`를 찾지 못했습니다._",
            "sources_excerpt": "_관련 출처 표 행 없음_",
            "discrepancies_excerpt": "_기존 불일치 분석 행 없음_",
        }

    # 1) Select top-matching subsections / table rows
    scored_chunks: List[Tuple[int, Dict[str, Any], List[str]]] = []
    for ch in tb["chunks"]:
        h_score = _score_text_match(ch["heading"], keywords, dates) * 2
        matched_rows: List[Tuple[int, str]] = []
        for r in ch["table_rows"]:
            rs = _score_text_match(r, keywords, dates)
            if rs > 0:
                matched_rows.append((rs, r))
        matched_rows.sort(key=lambda x: -x[0])
        best_rows = [r for _, r in matched_rows[:8]]
        if not best_rows and h_score >= 4 and ch["table_rows"]:
            best_rows = ch["table_rows"][:6]
        prose_score = _score_text_match(" ".join(ch["prose"][:6]), keywords, dates)
        total_score = h_score + sum(s for s, _ in matched_rows[:5]) + prose_score
        if total_score > 0:
            scored_chunks.append((total_score, ch, best_rows))

    scored_chunks.sort(key=lambda x: -x[0])
    body_lines = []
    row_budget = 8
    for _, ch, rows in scored_chunks[:3]:
        body_lines.append(f"#### {ch['heading']}")
        if ch["table_header"] and rows and row_budget > 0:
            take = rows[:row_budget]
            row_budget -= len(take)
            body_lines.extend(ch["table_header"])
            body_lines.extend(take)
        elif ch["prose"]:
            body_lines.append("\n".join(ch["prose"][:4])[:500])
        body_lines.append("")

    if not body_lines and tb["chunks"]:
        ch0 = tb["chunks"][0]
        body_lines.append(f"#### {ch0['heading']}")
        if ch0["table_header"] and ch0["table_rows"]:
            body_lines.extend(ch0["table_header"])
            body_lines.extend(ch0["table_rows"][:4])
        elif ch0["prose"]:
            body_lines.append("\n".join(ch0["prose"][:4])[:450])

    # 2) Related source rows from bottom verification table
    src_out: List[str] = []
    if tb["source_header"] and tb["source_rows"]:
        scored_src: List[Tuple[int, str]] = []
        for r in tb["source_rows"]:
            rl = r.upper()
            sc = _score_text_match(r, keywords, dates)
            if any(sid in rl for sid in src_hints):
                sc += 20
            if any(f"{ph}-S" in rl for ph in part_hints):
                sc += 6
            if sc > 0:
                scored_src.append((sc, r))
        scored_src.sort(key=lambda x: -x[0])
        picked_src = [r for _, r in scored_src[:10]] or tb["source_rows"][:6]
        src_out = tb["source_header"] + picked_src
    else:
        src_out = ["_관련 출처 표 행 없음_"]

    # 3) Related discrepancy rows
    disc_out: List[str] = []
    if tb["disc_header"] and tb["disc_rows"]:
        scored_d: List[Tuple[int, str]] = []
        for r in tb["disc_rows"]:
            sc = _score_text_match(r, keywords, dates)
            if any(f"{ph}-" in r.upper() for ph in part_hints):
                sc += 3
            if sc > 0:
                scored_d.append((sc, r))
        scored_d.sort(key=lambda x: -x[0])
        picked_d = [r for _, r in scored_d[:5]] or tb["disc_rows"][:4]
        disc_out = tb["disc_header"] + picked_d
    else:
        disc_out = ["_기존 불일치 분석 행 없음_"]

    return {
        "body_excerpt": "\n".join(body_lines).strip() or "_관련 본문 발췌 없음_",
        "sources_excerpt": "\n".join(src_out).strip(),
        "discrepancies_excerpt": "\n".join(disc_out).strip(),
    }


def render_brief_markdown(
    brief_id: str,
    tier: str,
    target: Dict[str, str],
    issues: Sequence[Dict[str, Any]],
    excerpts: Dict[str, str],
    generated_at: str,
) -> str:
    """Render a complete, copy-paste-ready Google Deep Research prompt Markdown file."""
    tmeta = TIER_META[tier]
    issue_ids = [str(i["issue_id"]) for i in issues]
    track_label = "조사 A (타임라인 연표)" if target["track"] == "A" else "조사 B (국가별 심화 백과사전)"

    issue_table_lines = [
        "| 이슈 ID | 유형 | 항목/주제 | 상세 내용 및 출처별 수치 | 기존 검증 방법 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for iss in issues:
        vals = [
            str(iss.get("issue_id") or ""),
            str(iss.get("issue_type") or ""),
            str(iss.get("topic") or "").replace("|", "\\|").replace("\n", " "),
            str(iss.get("detail") or "").replace("|", "\\|").replace("\n", " "),
            str(iss.get("method") or "").replace("|", "\\|").replace("\n", " "),
        ]
        issue_table_lines.append("| " + " | ".join(vals) + " |")

    sample_iid = issue_ids[0]
    return f"""# [WW2_Archive Deep Research 보완조사 지령서] {brief_id}

> **저장 파일명(5단계 패치 투입용):** `patches/incoming/{brief_id}.md`
> **생성 시각:** {generated_at} | **티어:** `{tier}` ({tmeta['label']}) | **트랙:** {track_label}
> **대상 정본 문서:** `{target['doc_path']}` (`{target['doc_id']}`)
> **포함 이슈 ({len(issue_ids)}건):** {', '.join(f'`{x}`' for x in issue_ids)}

---

## 1. 임무 정의 (Google Deep Research 실행 지시)
당신은 제2차 세계대전 역사 백과사전 프로젝트 **WW2_Archive (`G-M-Kim/WW2_DB`)**의 1차 사료·아카이브 검증 전문 연구원이다.
아래 대상 문서(`{target['doc_path']}`)에서 추출된 **미해결 이슈 {len(issue_ids)}건**에 대해서만 정밀 보완조사를 수행하고, 최하단의 **구조화 패치 형식**으로 최종 검증 결과를 작성하라.

### 절대 준수 4대 규칙
1. **출처·수치 날조 절대 금지:** 실제로 확인하지 못한 문헌, 페이지 번호, 문서번호(NARA/Bundesarchiv/TNA/IWM/JACAR 등), URL, 통계 수치를 단 1건도 추측하거나 날조하지 마라. 확인 불가 항목은 반드시 `확인 불가`로 명시하라.
2. **열람 상태 3단계 엄격 구분:**
   - `원문 열람`: 실제 웹 페이지·디지털 아카이브·PDF 원문을 직접 열어 본문·표·원본 문구를 확인한 경우에만 기재.
   - `메타데이터 확인`: 아카이브 카탈로그 목록·초록·색인·서지 정보만 확인한 경우.
   - `2차 인용`: 학술 단행본·공식 전사·논문·백과사전 등 2차 문헌을 통해 확인한 경우.
3. **수치 불일치 시 임의 선택 금지:** 복수 사료 간 병력·사상자·생산량·표결 수치 등이 여전히 다를 경우 하나의 숫자를 임의로 채택하지 말고, 각 출처의 **집계 기준·조사 시기·포함 범위 차이**를 병렬 비교 서술하라.
4. **전체 문서 재작성 금지 (구조화 패치만 출력):** 대상 문서 전체를 다시 쓰지 마라. 보고서 최하단(또는 최상단)에 반드시 아래 **섹션 5의 이슈 ID별 구조화 패치 블록(`### [이슈ID] 최종 검증 패치`)**을 빠짐없이 출력하라.

---

## 2. 검증 대상 미해결 이슈 ({len(issue_ids)}건)
{chr(10).join(issue_table_lines)}

---

## 3. 기존 정본 발췌 (해당 이슈 직접 연관 구간)
{excerpts['body_excerpt']}

### 3-1. 기존 `[출처 및 사료 검증]` 관련 행
{excerpts['sources_excerpt']}

### 3-2. 기존 `[수치·사료 불일치 분석]` 관련 행
{excerpts['discrepancies_excerpt']}

---

## 4. 조사 수행 체크리스트
- 각 이슈 ID별로 공신력 있는 1차 아카이브(NARA, UK TNA, Bundesarchiv, IWM, Hansard, FRUS, JACAR, 방위연구소 전사총서, Gallica 등) 또는 표준 학술 연구서를 우선 탐색하라.
- 확인된 URL은 실제로 접근 가능한 공식 링크만 기재하고, 문서번호·권호·페이지·카탈로그 ID를 정확히 적시하라.
- 오프라인 아카이브 직접 방문이 필요해 웹 검색으로 확정할 수 없는 항목은 억지로 결론짓지 말고 판정을 `in_progress` 또는 `deferred`로 기재하라.

---

## 5. 필수 출력 형식 (5단계 자동 패치 반영 규격)
**보고서 최하단에 각 이슈 ID마다 아래 Markdown 블록을 정확히 출력하라:**

```markdown
### [{sample_iid}] 최종 검증 패치
- **판정:** `resolved` | `in_progress` | `deferred` (택 1)
- **검증 요약:** (핵심 검증 결론 2~4문장)
- **수정·보강 문구:**
  > (기존 정본에 오버라이드 보충 사료로 결합할 확정 서술 및 수치 비교. 원문 훼손 금지)
- **신규·갱신 출처 표:**
  | ID | 문서명 / 저작물 | 작성 주체 | 작성일 | URL 또는 식별자 | 페이지·표·문서번호 | 열람 상태 |
  | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
  | SUP-S1 | ... | ... | ... | ... | ... | 원문 열람 / 메타데이터 확인 / 2차 인용 |
- **불일치 분석 추가 행:** (해당 시 기재, 없으면 `해당 없음`)
  | 항목 | 출처별 수치 | 차이 원인 분석 |
  | :--- | :--- | :--- |
  | ... | ... | ... |
```

*(위 블록을 본 지령서에 포함된 모든 이슈 ID — {', '.join(issue_ids)} — 에 대해 각각 작성하고, 완료된 전체 응답을 `patches/incoming/{brief_id}.md`로 저장하라.)*
"""


def _scan_applied_patches(repo_root: Path) -> Tuple[Set[str], Set[str]]:
    """Detect Brief IDs and Issue IDs already reflected in patches/applied/."""
    applied_dir = repo_root / "patches" / "applied"
    if not applied_dir.exists():
        return set(), set()
    brief_ids: Set[str] = set()
    issue_ids: Set[str] = set()
    for p in applied_dir.glob("*.md"):
        m = re.match(r"^(DR-T[123]-[AB]-\d{4})", p.stem, re.IGNORECASE)
        if m:
            brief_ids.add(m.group(1).upper())
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for im in re.finditer(r"(?:^#{2,4}\s+\*{0,2}\[?((?:ISS|ISSUE)-\d+)\]?\s*최종\s*검증\s*패치)", txt, re.M | re.I):
            issue_ids.add(im.group(1).upper())
    return brief_ids, issue_ids


def _render_launcher_html(manifest: Dict[str, Any], prompts_by_id: Dict[str, str]) -> str:
    """Build a self-contained single-file local HTML launcher (works offline via file:// without CORS issues)."""
    payload = {
        "generated_at": manifest["generated_at"],
        "summary": manifest["summary"],
        "briefs": manifest["briefs"],
        "prompts": prompts_by_id,
    }
    # Escape closing script tags safely inside embedded JSON
    safe_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>WW2_Archive — Stage 4 Deep Research 원클릭 런처</title>
  <style>
    :root {{
      --bg: #0f1217;
      --surface: #171b22;
      --surface-2: #1e242e;
      --border: rgba(255, 255, 255, 0.12);
      --border-strong: rgba(255, 255, 255, 0.24);
      --text: #eef1f6;
      --muted: #9aa4b5;
      --accent: #d9a441;
      --accent-soft: rgba(217, 164, 65, 0.16);
      --t1: #f87171;
      --t2: #60a5fa;
      --t3: #a78bfa;
      --ok: #34d399;
      --ok-soft: rgba(52, 211, 153, 0.16);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Malgun Gothic", "Noto Sans KR", sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }}
    .wrap {{
      max-width: 1380px;
      margin: 0 auto;
      padding: 20px 22px 64px;
    }}
    header.hero {{
      display: flex;
      flex-wrap: wrap;
      align-items: flex-end;
      justify-content: space-between;
      gap: 14px;
      padding-bottom: 18px;
      border-bottom: 1px solid var(--border);
      margin-bottom: 18px;
    }}
    .hero h1 {{
      margin: 0 0 4px;
      font-size: 22px;
      letter-spacing: -0.02em;
    }}
    .hero-sub {{
      font-size: 13px;
      color: var(--muted);
    }}
    .hero-actions {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }}
    .progress-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 12px;
      margin-bottom: 18px;
    }}
    .stat-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 14px;
    }}
    .stat-top {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      font-size: 12px;
      color: var(--muted);
      margin-bottom: 6px;
    }}
    .stat-val {{
      font-size: 17px;
      font-weight: 700;
      color: var(--text);
    }}
    .bar-track {{
      height: 7px;
      background: rgba(255, 255, 255, 0.08);
      border-radius: 999px;
      overflow: hidden;
      margin-top: 6px;
    }}
    .bar-fill {{
      height: 100%;
      background: var(--ok);
      width: 0%;
      transition: width 0.25s ease;
    }}
    .bar-fill.t1 {{ background: var(--t1); }}
    .bar-fill.t2 {{ background: var(--t2); }}
    .bar-fill.t3 {{ background: var(--t3); }}
    .bar-fill.gold {{ background: var(--accent); }}

    .filter-bar {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 14px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 10px;
      margin-bottom: 16px;
      position: sticky;
      top: 8px;
      z-index: 20;
      box-shadow: 0 10px 28px rgba(0, 0, 0, 0.4);
    }}
    .pill-group {{
      display: inline-flex;
      flex-wrap: wrap;
      gap: 4px;
    }}
    .pill, .btn {{
      appearance: none;
      border: 1px solid var(--border);
      background: var(--surface-2);
      color: var(--text);
      font-family: inherit;
      font-size: 12.5px;
      padding: 6px 11px;
      border-radius: 7px;
      cursor: pointer;
      transition: all 0.15s ease;
    }}
    .pill:hover, .btn:hover {{
      border-color: var(--border-strong);
      background: #272e3a;
    }}
    .pill.active {{
      background: var(--accent);
      border-color: var(--accent);
      color: #111;
      font-weight: 700;
    }}
    .btn-primary {{
      background: var(--accent-soft);
      border-color: rgba(217, 164, 65, 0.55);
      color: #f6d58e;
      font-weight: 600;
    }}
    .btn-primary:hover {{
      background: rgba(217, 164, 65, 0.3);
      color: #fff;
    }}
    .select-input, .search-input {{
      background: #101319;
      border: 1px solid var(--border);
      color: var(--text);
      font-family: inherit;
      font-size: 12.5px;
      padding: 6px 10px;
      border-radius: 7px;
      outline: none;
    }}
    .search-input {{
      flex: 1 1 220px;
      min-width: 180px;
    }}
    .toggle-label {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 12.5px;
      color: var(--text);
      cursor: pointer;
      user-select: none;
      padding: 4px 6px;
    }}
    .result-meta {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
      font-size: 12.5px;
      color: var(--muted);
      margin-bottom: 12px;
    }}

    .cards-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(410px, 1fr));
      gap: 12px;
    }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px 16px;
      display: flex;
      flex-direction: column;
      gap: 9px;
      transition: border-color 0.15s ease, opacity 0.15s ease;
    }}
    .card:hover {{ border-color: var(--border-strong); }}
    .card.is-done {{
      opacity: 0.62;
      border-color: rgba(52, 211, 153, 0.35);
    }}
    .card-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }}
    .brief-id {{
      font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
      font-size: 14px;
      font-weight: 700;
      color: #fff;
    }}
    .badge {{
      display: inline-block;
      font-size: 11px;
      padding: 2px 7px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: rgba(255, 255, 255, 0.05);
      color: var(--muted);
    }}
    .badge.t1 {{ color: #fca5a5; border-color: rgba(248, 113, 113, 0.45); background: rgba(248, 113, 113, 0.12); }}
    .badge.t2 {{ color: #93c5fd; border-color: rgba(96, 165, 250, 0.45); background: rgba(96, 165, 250, 0.12); }}
    .badge.t3 {{ color: #c4b5fd; border-color: rgba(167, 139, 250, 0.45); background: rgba(167, 139, 250, 0.12); }}
    .badge.applied {{ color: var(--ok); border-color: rgba(52, 211, 153, 0.5); background: var(--ok-soft); font-weight: 600; }}
    .doc-path {{
      font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
      font-size: 11.5px;
      color: var(--muted);
      word-break: break-all;
    }}
    .issue-chips {{
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
    }}
    .issue-chip {{
      font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
      font-size: 11px;
      padding: 2px 6px;
      border-radius: 4px;
      background: rgba(255, 255, 255, 0.07);
      color: #e2e8f0;
    }}
    .preview-line {{
      font-size: 13px;
      color: #d6dce6;
      overflow: hidden;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
    }}
    .card-actions {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 6px;
      margin-top: auto;
      padding-top: 6px;
      border-top: 1px solid rgba(255, 255, 255, 0.06);
    }}
    .done-check {{
      margin-left: auto;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 12px;
      color: var(--muted);
      cursor: pointer;
    }}
    .pagination {{
      margin-top: 18px;
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 10px;
    }}

    /* Preview Modal */
    .modal-backdrop {{
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.72);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 80;
      padding: 20px;
    }}
    .modal-backdrop.open {{ display: flex; }}
    .modal-box {{
      background: var(--surface);
      border: 1px solid var(--border-strong);
      border-radius: 12px;
      width: min(920px, 96vw);
      max-height: 88vh;
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }}
    .modal-head {{
      padding: 14px 18px;
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
    }}
    .modal-pre {{
      margin: 0;
      padding: 16px 18px;
      overflow: auto;
      font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
      font-size: 12px;
      line-height: 1.6;
      white-space: pre-wrap;
      word-break: break-word;
      color: #e5e7eb;
    }}

    /* Toast */
    .toast {{
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #14332a;
      border: 1px solid rgba(52, 211, 153, 0.65);
      color: #d1fae5;
      padding: 10px 16px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.5);
      opacity: 0;
      transform: translateY(8px);
      pointer-events: none;
      transition: all 0.2s ease;
      z-index: 100;
    }}
    .toast.show {{ opacity: 1; transform: translateY(0); }}

    @media (max-width: 640px) {{
      .cards-grid {{ grid-template-columns: 1fr; }}
      .filter-bar {{ position: static; }}
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header class="hero">
      <div>
        <h1>WW2_Archive — Stage 4 Deep Research 원클릭 런처</h1>
        <div class="hero-sub" id="heroSub">데이터 로딩 중...</div>
      </div>
      <div class="hero-actions">
        <button class="btn" id="btnExportProgress" type="button">진행 상태 JSON 내보내기</button>
        <button class="btn" id="btnResetLocal" type="button">로컬 체크 초기화</button>
      </div>
    </header>

    <section class="progress-grid" id="progressGrid"></section>

    <section class="filter-bar" aria-label="Brief 필터">
      <div class="pill-group" id="tierPills">
        <button class="pill active" type="button" data-tier="ALL">전체 티어</button>
        <button class="pill" type="button" data-tier="T1_discrepancy_fact">T1 수치·사실</button>
        <button class="pill" type="button" data-tier="T2_archive_media">T2 아카이브·미디어</button>
        <button class="pill" type="button" data-tier="T3_bulk_unverified">T3 포괄 미열람</button>
      </div>

      <div class="pill-group" id="trackPills">
        <button class="pill active" type="button" data-track="ALL">전체 트랙</button>
        <button class="pill" type="button" data-track="A">조사 A</button>
        <button class="pill" type="button" data-track="B">조사 B</button>
      </div>

      <select id="groupSelect" class="select-input" aria-label="연도/국가 필터">
        <option value="ALL">연도 / 국가: 전체</option>
      </select>

      <input id="searchInput" class="search-input" type="search" placeholder="Brief ID, 이슈 ID(ISS/ISSUE), 문서명, 키워드 검색..." />

      <label class="toggle-label">
        <input id="onlyPendingToggle" type="checkbox" checked />
        <span>미완료만 보기</span>
      </label>
    </section>

    <div class="result-meta">
      <span id="resultCount"></span>
      <span>사용법: <b>[Deep Research 프롬프트 복사]</b> → Google Deep Research 붙여넣기 → 결과를 <code>patches/incoming/&lt;Brief_ID&gt;.md</code>로 저장</span>
    </div>

    <section class="cards-grid" id="cardsGrid"></section>
    <div class="pagination" id="pagination"></div>
  </div>

  <div class="modal-backdrop" id="previewModal" role="dialog" aria-modal="true">
    <div class="modal-box">
      <div class="modal-head">
        <strong id="modalTitle">프롬프트 미리보기</strong>
        <div style="display:flex;gap:8px;">
          <button class="btn btn-primary" id="btnModalCopy" type="button">Deep Research 프롬프트 복사</button>
          <button class="btn" id="btnModalClose" type="button">닫기 ✕</button>
        </div>
      </div>
      <pre class="modal-pre" id="modalPre"></pre>
    </div>
  </div>

  <div class="toast" id="toast"></div>

  <script id="briefsData" type="application/json">{safe_json}</script>
  <script>
    "use strict";
    const STORAGE_KEY = "ww2_archive_dr_launcher_done_v1";
    const PAGE_SIZE = 48;

    const DATA = JSON.parse(document.getElementById("briefsData").textContent);
    const BRIEFS = DATA.briefs || [];
    const PROMPTS = DATA.prompts || {{}};

    const STATE = {{
      tier: "ALL",
      track: "ALL",
      group: "ALL",
      query: "",
      onlyPending: true,
      page: 1,
      localDone: new Set(),
      modalBriefId: null,
    }};

    function loadLocalDone() {{
      try {{
        const raw = localStorage.getItem(STORAGE_KEY);
        if (raw) {{
          const arr = JSON.parse(raw);
          if (Array.isArray(arr)) STATE.localDone = new Set(arr);
        }}
      }} catch (_) {{}}
    }}

    function saveLocalDone() {{
      try {{
        localStorage.setItem(STORAGE_KEY, JSON.stringify(Array.from(STATE.localDone)));
      }} catch (_) {{}}
    }}

    function isBriefDone(b) {{
      return Boolean(b.applied) || STATE.localDone.has(b.brief_id);
    }}

    function esc(s) {{
      return String(s == null ? "" : s)
        .replace(/&/g, "&amp;").replace(/</g, "&lt;")
        .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    }}

    let toastTimer = null;
    function showToast(msg) {{
      const el = document.getElementById("toast");
      el.textContent = msg;
      el.classList.add("show");
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => el.classList.remove("show"), 2000);
    }}

    async function copyToClipboard(text, label) {{
      try {{
        await navigator.clipboard.writeText(text);
        showToast(label);
      }} catch (_) {{
        const ta = document.createElement("textarea");
        ta.value = text;
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        document.execCommand("copy");
        document.body.removeChild(ta);
        showToast(label);
      }}
    }}

    function populateGroupSelect() {{
      const sel = document.getElementById("groupSelect");
      const seen = new Map();
      for (const b of BRIEFS) {{
        if (STATE.track !== "ALL" && b.track !== STATE.track) continue;
        if (!seen.has(b.group_key)) seen.set(b.group_key, b.group_label);
      }}
      const opts = ['<option value="ALL">연도 / 국가: 전체</option>'];
      for (const [k, label] of seen.entries()) {{
        opts.push(`<option value="${{esc(k)}}">${{esc(label)}}</option>`);
      }}
      sel.innerHTML = opts.join("");
      if (STATE.group !== "ALL" && !seen.has(STATE.group)) STATE.group = "ALL";
      sel.value = STATE.group;
    }}

    function renderProgress() {{
      const s = DATA.summary || {{}};
      document.getElementById("heroSub").textContent =
        `생성 시각: ${{DATA.generated_at}} · 미해결 오픈 이슈 ${{(s.total_open_issues || 0).toLocaleString()}}건 → 총 ${{(s.total_briefs || 0).toLocaleString()}}개 독립 Brief (이미 해결된 이슈 ${{(s.skipped_resolved_issues || 0).toLocaleString()}}건 자동 제외)`;

      const calc = (fn) => {{
        const subset = BRIEFS.filter(fn);
        const done = subset.filter(isBriefDone).length;
        const total = subset.length;
        const pct = total ? Math.round((100 * done) / total) : 0;
        return {{ total, done, pending: total - done, pct }};
      }};

      const blocks = [
        {{ title: "전체 Brief 진행률", cls: "gold", ...calc(() => true) }},
        {{ title: "T1 · 수치불일치·사실검증", cls: "t1", ...calc((b) => b.tier === "T1_discrepancy_fact") }},
        {{ title: "T2 · 아카이브·사진·영상", cls: "t2", ...calc((b) => b.tier === "T2_archive_media") }},
        {{ title: "T3 · 포괄 원문 미열람", cls: "t3", ...calc((b) => b.tier === "T3_bulk_unverified") }},
        {{ title: "조사 A (타임라인 연표)", cls: "", ...calc((b) => b.track === "A") }},
        {{ title: "조사 B (국가별 백과사전)", cls: "", ...calc((b) => b.track === "B") }},
      ];

      document.getElementById("progressGrid").innerHTML = blocks
        .map(
          (b) => `
          <div class="stat-card">
            <div class="stat-top"><span>${{esc(b.title)}}</span><span>${{b.pct}}%</span></div>
            <div class="stat-val">완료 ${{b.done.toLocaleString()}} / 대기 ${{b.pending.toLocaleString()}} <span style="font-size:12px;color:var(--muted);font-weight:400;">(총 ${{b.total.toLocaleString()}})</span></div>
            <div class="bar-track"><div class="bar-fill ${{b.cls}}" style="width:${{b.pct}}%"></div></div>
          </div>`
        )
        .join("");
    }}

    function getFilteredBriefs() {{
      const q = STATE.query.trim().toLowerCase();
      return BRIEFS.filter((b) => {{
        if (STATE.tier !== "ALL" && b.tier !== STATE.tier) return false;
        if (STATE.track !== "ALL" && b.track !== STATE.track) return false;
        if (STATE.group !== "ALL" && b.group_key !== STATE.group) return false;
        if (STATE.onlyPending && isBriefDone(b)) return false;
        if (q) {{
          const hay = (
            b.brief_id + " " + b.doc_id + " " + b.doc_path + " " +
            b.group_label + " " + b.issue_ids.join(" ") + " " + b.preview
          ).toLowerCase();
          if (!hay.includes(q)) return false;
        }}
        return true;
      }});
    }}

    function renderCards() {{
      const filtered = getFilteredBriefs();
      const totalPages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
      if (STATE.page > totalPages) STATE.page = totalPages;
      const start = (STATE.page - 1) * PAGE_SIZE;
      const slice = filtered.slice(start, start + PAGE_SIZE);

      document.getElementById("resultCount").textContent =
        `표시 중: ${{filtered.length.toLocaleString()}}개 Brief (페이지 ${{STATE.page}} / ${{totalPages}})`;

      const grid = document.getElementById("cardsGrid");
      if (!slice.length) {{
        grid.innerHTML = '<div style="grid-column:1/-1;text-align:center;padding:48px;color:var(--muted);">조건에 맞는 대기 Brief가 없습니다.</div>';
        document.getElementById("pagination").innerHTML = "";
        return;
      }}

      grid.innerHTML = slice
        .map((b) => {{
          const done = isBriefDone(b);
          const tCls = b.tier_code.toLowerCase();
          const saveName = `${{b.brief_id}}.md`;
          return `
            <article class="card${{done ? " is-done" : ""}}" data-brief="${{esc(b.brief_id)}}">
              <div class="card-head">
                <span class="brief-id">${{esc(b.brief_id)}}</span>
                <div style="display:flex;gap:5px;flex-wrap:wrap;">
                  <span class="badge ${{tCls}}">${{esc(b.tier_short)}}</span>
                  <span class="badge">조사 ${{esc(b.track)}} · ${{esc(b.group_label)}}</span>
                  ${{b.applied ? '<span class="badge applied">✓ applied 반영됨</span>' : ""}}
                </div>
              </div>
              <div class="doc-path">${{esc(b.doc_path)}}</div>
              <div class="issue-chips">
                ${{b.issue_ids.map((id) => `<span class="issue-chip">${{esc(id)}}</span>`).join("")}}
              </div>
              <div class="preview-line" title="${{esc(b.preview)}}">${{esc(b.preview)}}</div>
              <div class="card-actions">
                <button class="btn btn-primary" type="button" data-copy-prompt="${{esc(b.brief_id)}}">Deep Research 프롬프트 복사</button>
                <button class="btn" type="button" data-copy-name="${{esc(saveName)}}">파일명 복사</button>
                <button class="btn" type="button" data-preview="${{esc(b.brief_id)}}">미리보기</button>
                <label class="done-check">
                  <input type="checkbox" data-toggle-done="${{esc(b.brief_id)}}" ${{done ? "checked" : ""}} ${{b.applied ? "disabled" : ""}} />
                  <span>${{b.applied ? "자동완료" : "완료"}}</span>
                </label>
              </div>
            </article>`;
        }})
        .join("");

      grid.querySelectorAll("[data-copy-prompt]").forEach((btn) => {{
        btn.addEventListener("click", () => {{
          const bid = btn.dataset.copyPrompt;
          const txt = PROMPTS[bid] || "";
          copyToClipboard(txt, `복사됨! (${{bid}} Deep Research 프롬프트)`);
        }});
      }});

      grid.querySelectorAll("[data-copy-name]").forEach((btn) => {{
        btn.addEventListener("click", () => {{
          const fn = btn.dataset.copyName;
          copyToClipboard(fn, `저장 파일명 복사됨: ${{fn}}`);
        }});
      }});

      grid.querySelectorAll("[data-preview]").forEach((btn) => {{
        btn.addEventListener("click", () => {{
          const bid = btn.dataset.preview;
          STATE.modalBriefId = bid;
          document.getElementById("modalTitle").textContent = `${{bid}} — Google Deep Research 프롬프트 전문`;
          document.getElementById("modalPre").textContent = PROMPTS[bid] || "";
          document.getElementById("previewModal").classList.add("open");
        }});
      }});

      grid.querySelectorAll("[data-toggle-done]").forEach((chk) => {{
        chk.addEventListener("change", () => {{
          const bid = chk.dataset.toggleDone;
          if (chk.checked) STATE.localDone.add(bid);
          else STATE.localDone.delete(bid);
          saveLocalDone();
          renderProgress();
          renderCards();
        }});
      }});

      const pag = document.getElementById("pagination");
      if (totalPages > 1) {{
        pag.innerHTML = `
          <button class="btn" id="btnPagePrev" type="button" ${{STATE.page <= 1 ? "disabled" : ""}}>◀ 이전</button>
          <span style="font-size:12.5px;color:var(--muted);">${{STATE.page}} / ${{totalPages}}</span>
          <button class="btn" id="btnPageNext" type="button" ${{STATE.page >= totalPages ? "disabled" : ""}}>다음 ▶</button>
        `;
        document.getElementById("btnPagePrev").addEventListener("click", () => {{
          if (STATE.page > 1) {{ STATE.page -= 1; renderCards(); window.scrollTo({{ top: 0, behavior: "smooth" }}); }}
        }});
        document.getElementById("btnPageNext").addEventListener("click", () => {{
          if (STATE.page < totalPages) {{ STATE.page += 1; renderCards(); window.scrollTo({{ top: 0, behavior: "smooth" }}); }}
        }});
      }} else {{
        pag.innerHTML = "";
      }}
    }}

    function bindEvents() {{
      document.querySelectorAll("#tierPills .pill").forEach((btn) => {{
        btn.addEventListener("click", () => {{
          STATE.tier = btn.dataset.tier;
          STATE.page = 1;
          document.querySelectorAll("#tierPills .pill").forEach((p) => p.classList.toggle("active", p === btn));
          renderCards();
        }});
      }});

      document.querySelectorAll("#trackPills .pill").forEach((btn) => {{
        btn.addEventListener("click", () => {{
          STATE.track = btn.dataset.track;
          STATE.page = 1;
          document.querySelectorAll("#trackPills .pill").forEach((p) => p.classList.toggle("active", p === btn));
          populateGroupSelect();
          renderCards();
        }});
      }});

      document.getElementById("groupSelect").addEventListener("change", (e) => {{
        STATE.group = e.target.value;
        STATE.page = 1;
        renderCards();
      }});

      document.getElementById("searchInput").addEventListener("input", (e) => {{
        STATE.query = e.target.value;
        STATE.page = 1;
        renderCards();
      }});

      document.getElementById("onlyPendingToggle").addEventListener("change", (e) => {{
        STATE.onlyPending = e.target.checked;
        STATE.page = 1;
        renderCards();
      }});

      document.getElementById("btnModalClose").addEventListener("click", () => {{
        document.getElementById("previewModal").classList.remove("open");
      }});
      document.getElementById("previewModal").addEventListener("click", (e) => {{
        if (e.target.id === "previewModal") e.target.classList.remove("open");
      }});
      document.getElementById("btnModalCopy").addEventListener("click", () => {{
        if (STATE.modalBriefId) {{
          copyToClipboard(PROMPTS[STATE.modalBriefId] || "", `복사됨! (${{STATE.modalBriefId}} 프롬프트)`);
        }}
      }});

      document.getElementById("btnExportProgress").addEventListener("click", () => {{
        const obj = {{
          exported_at: new Date().toISOString(),
          local_done_brief_ids: Array.from(STATE.localDone).sort(),
          applied_brief_ids: BRIEFS.filter((b) => b.applied).map((b) => b.brief_id),
        }};
        const blob = new Blob([JSON.stringify(obj, null, 2)], {{ type: "application/json;charset=utf-8" }});
        const a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = "dr_launcher_progress.json";
        a.click();
        URL.revokeObjectURL(a.href);
        showToast("진행 상태 JSON 저장 완료");
      }});

      document.getElementById("btnResetLocal").addEventListener("click", () => {{
        if (!confirm("로컬 완료 체크를 모두 초기화할까요? (patches/applied 반영 항목은 유지됩니다)")) return;
        STATE.localDone.clear();
        saveLocalDone();
        renderProgress();
        renderCards();
        showToast("로컬 체크 초기화 완료");
      }});

      document.addEventListener("keydown", (e) => {{
        if (e.key === "Escape") document.getElementById("previewModal").classList.remove("open");
      }});
    }}

    loadLocalDone();
    populateGroupSelect();
    bindEvents();
    renderProgress();
    renderCards();
  </script>
</body>
</html>
"""


def _issue_num_key(issue: Dict[str, Any]) -> Tuple[int, str]:
    iid = str(issue.get("issue_id") or "")
    m = re.search(r"(\d+)$", iid)
    return (int(m.group(1)) if m else 999999, iid)


def _doc_group_sort_key(item: Tuple[str, str, str]) -> Tuple[int, int, str]:
    tier, track, doc_id = item
    t_idx = TIER_ORDER.index(tier) if tier in TIER_ORDER else 9
    tr_idx = 0 if track == "A" else 1
    if doc_id.startswith("PRE-"):
        return (t_idx, tr_idx, f"0_{doc_id}")
    if doc_id.startswith("POST-"):
        return (t_idx, tr_idx, f"2_{doc_id}")
    return (t_idx, tr_idx, f"1_{doc_id}")


def generate_dr_briefs(
    repo_root: Path = REPO_ROOT,
    clean_existing: bool = True,
) -> Dict[str, Any]:
    root = Path(repo_root).resolve()
    master_path = root / "issues" / "master_issues_all.json"
    if not master_path.exists():
        raise FileNotFoundError(f"Missing merged issues ledger: {master_path}")

    master_data = json.loads(master_path.read_text(encoding="utf-8"))
    all_issues = master_data.get("issues") or []

    open_issues: List[Dict[str, Any]] = []
    skipped_resolved = 0
    skipped_hold = 0
    for iss in all_issues:
        st = str(iss.get("status") or "").strip().lower()
        raw_st = str(iss.get("raw_status") or "").strip()
        if st == "open" or (not st and raw_st == "미해결"):
            open_issues.append(iss)
        elif st == "resolved" or raw_st == "해결":
            skipped_resolved += 1
        else:
            skipped_hold += 1

    # Ensure patches/ directories exist cleanly
    (root / "patches" / "incoming").mkdir(parents=True, exist_ok=True)
    (root / "patches" / "applied").mkdir(parents=True, exist_ok=True)
    applied_brief_ids, applied_issue_ids = _scan_applied_patches(root)

    # Group open issues by (tier, track, canonical_doc_id)
    grouped: Dict[Tuple[str, str, str], List[Tuple[Dict[str, Any], Dict[str, str]]]] = defaultdict(list)
    tier_issue_counts: Counter[str] = Counter()
    track_issue_counts: Counter[str] = Counter()

    for iss in open_issues:
        tier = classify_dr_tier(iss)
        target = resolve_issue_target_doc(iss)
        grouped[(tier, target["track"], target["doc_id"])].append((iss, target))
        tier_issue_counts[tier] += 1
        track_issue_counts[target["track"]] += 1

    tools_dir = root / "tools"
    briefs_root = tools_dir / "briefs"
    if clean_existing and briefs_root.exists():
        shutil.rmtree(briefs_root)
    for tier in TIER_ORDER:
        (briefs_root / tier).mkdir(parents=True, exist_ok=True)

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    cache = DocContextCache(root)

    seq_counters: Counter[Tuple[str, str]] = Counter()
    brief_records: List[Dict[str, Any]] = []
    prompts_by_id: Dict[str, str] = {}
    tier_brief_counts: Counter[str] = Counter()
    track_brief_counts: Counter[str] = Counter()

    for key in sorted(grouped.keys(), key=_doc_group_sort_key):
        tier, track, doc_id = key
        tmeta = TIER_META[tier]
        max_batch = int(tmeta["max_batch"])
        entries = sorted(grouped[key], key=lambda pair: _issue_num_key(pair[0]))
        target = entries[0][1]

        for start_i in range(0, len(entries), max_batch):
            chunk = [pair[0] for pair in entries[start_i : start_i + max_batch]]
            seq_counters[(tier, track)] += 1
            seq_num = seq_counters[(tier, track)]
            brief_id = f"DR-{tmeta['code']}-{track}-{seq_num:04d}"

            excerpts = extract_targeted_context(target, chunk, cache)
            md_content = render_brief_markdown(brief_id, tier, target, chunk, excerpts, now_iso)

            brief_rel = f"tools/briefs/{tier}/{brief_id}.md"
            (root / brief_rel).write_text(md_content, encoding="utf-8")

            preview_topics = " · ".join(
                str(i.get("topic") or i.get("detail") or "")[:60].strip() for i in chunk[:2]
            )
            chunk_iids = [str(i["issue_id"]) for i in chunk]
            is_applied = (brief_id in applied_brief_ids) or (
                bool(chunk_iids) and all(iid.upper() in applied_issue_ids for iid in chunk_iids)
            )
            brief_records.append(
                {
                    "brief_id": brief_id,
                    "tier": tier,
                    "tier_code": tmeta["code"],
                    "tier_label": tmeta["label"],
                    "tier_short": tmeta["short_label"],
                    "track": track,
                    "doc_id": doc_id,
                    "doc_path": target["doc_path"],
                    "group_key": target["group_key"],
                    "group_label": target["group_label"],
                    "issue_ids": chunk_iids,
                    "issue_count": len(chunk),
                    "preview": preview_topics,
                    "brief_file": brief_rel,
                    "expected_patch_file": f"patches/incoming/{brief_id}.md",
                    "applied": is_applied,
                }
            )
            prompts_by_id[brief_id] = md_content
            tier_brief_counts[tier] += 1
            track_brief_counts[track] += 1

    manifest = {
        "generated_at": now_iso,
        "schema_version": "dr_briefs_v1.0",
        "summary": {
            "total_master_issues": len(all_issues),
            "total_open_issues": len(open_issues),
            "skipped_resolved_issues": skipped_resolved,
            "skipped_hold_issues": skipped_hold,
            "total_briefs": len(brief_records),
            "applied_briefs": sum(1 for b in brief_records if b["applied"]),
            "by_tier_briefs": {t: tier_brief_counts.get(t, 0) for t in TIER_ORDER},
            "by_tier_issues": {t: tier_issue_counts.get(t, 0) for t in TIER_ORDER},
            "by_track_briefs": {"A": track_brief_counts.get("A", 0), "B": track_brief_counts.get("B", 0)},
            "by_track_issues": {"A": track_issue_counts.get("A", 0), "B": track_issue_counts.get("B", 0)},
        },
        "briefs": brief_records,
    }

    (tools_dir / "briefs_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    launcher_html = _render_launcher_html(manifest, prompts_by_id)
    (tools_dir / "brief_launcher.html").write_text(launcher_html, encoding="utf-8")

    return manifest


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Generate Stage 4 Deep Research briefs and local HTML launcher")
    parser.add_argument("--repo-root", default=str(REPO_ROOT))
    args = parser.parse_args(argv)

    manifest = generate_dr_briefs(Path(args.repo_root))
    s = manifest["summary"]
    print(
        f"[DR Briefs PASS] open_issues={s['total_open_issues']:,} "
        f"(resolved_excluded={s['skipped_resolved_issues']}, hold_excluded={s['skipped_hold_issues']}) "
        f"-> briefs={s['total_briefs']:,} (applied={s['applied_briefs']})"
    )
    for t in TIER_ORDER:
        print(f"  - {t}: {s['by_tier_briefs'][t]:,} briefs ({s['by_tier_issues'][t]:,} issues)")
    print(
        f"  - Track A: {s['by_track_briefs']['A']:,} briefs ({s['by_track_issues']['A']:,} issues) | "
        f"Track B: {s['by_track_briefs']['B']:,} briefs ({s['by_track_issues']['B']:,} issues)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
