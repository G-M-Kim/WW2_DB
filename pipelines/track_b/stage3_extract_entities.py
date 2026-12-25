"""Stage B3: Category-group entity extraction, place aliases, and scale_score validation.

Dedicated parsers for all 6 Track B category groups:
1. 01~06 (Equipment & Technology): spec table rows, deployment_status (제식/시제품/계획), archive photo IDs.
2. 07~09 (Personnel): person cards (name, native_name, lifespan, role, period, achievements, battles, archive_photo_id).
3. 10 (Speech Videos): 4-class authenticity (당대 원본/후대 편집/재연/출처 불명), archive_id, needs_human_review.
4. 11~15 (Industry, Population, Place Names, Territory, Resources): structured stat tables +
   historical <-> modern place synonym dictionary (data/track_b/place_aliases.json from cat 13).
5. 16~19 (Industrial Centers & Military Bases): strict scale_score validation (int 1..10 or null) +
   opening (16) vs ending (17) comparison metadata.
6. 20~22 (Military Doctrine): structured sections (theory, command/training, success, failures, gap).

Outputs:
- data/track_b/full_json/{country}/{NN-slug}.json
- data/track_b/entities_index.json
- data/track_b/place_aliases.json
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from pipelines.common.markdown_utils import (
    PIPELINE_VERSION,
    parse_markdown_table_rows,
    slugify_ascii,
    strip_md_bold,
)
from pipelines.common.paths import COUNTRY_NAMES_KO, REPO_ROOT, ensure_workspace_dirs

ANCHOR_LINE_RE = re.compile(r'^<a id="([^"]+)"></a>$')
HEADING_RE = re.compile(r"^(#{2,6})\s+(.+)$")

ARCHIVE_ID_RE = re.compile(
    r"(?:BArch\s+Bild\s+[A-Za-z0-9\-/]+|Bundesarchiv\s+Bild\s+[A-Za-z0-9\-/]+|"
    r"IWM\s+[A-Z]{1,4}\s*\d+[A-Z]?|NARA\s+[A-Za-z0-9\-/]+|USN\s+\d+|"
    r"RG\s*\d+[A-Za-z0-9\-/]*|File:[^\s\]|,;]+|ECPAD\s+[A-Za-z0-9\-/]+|"
    r"LC-[A-Za-z0-9\-]+|NH\s*\d+|80-G-\d+|111-SC-\d+|208-[A-Z]+-\d+|"
    r"RGAKFD\s+[A-Za-z0-9\-/]+|USAM\s+[A-Za-z0-9\-/]+|USMM\s+[A-Za-z0-9\-/]+|"
    r"Istituto\s+Luce\s+[A-Za-z0-9\-/]+|BSP-[0-9\-]+)",
    re.IGNORECASE,
)


class ScaleScoreValidationError(RuntimeError):
    """Raised when a facility scale_score in categories 16~19 is neither int 1..10 nor None."""


def split_body_into_sections(body_md: str) -> List[Dict[str, Any]]:
    """Parse anchored body Markdown into ordered sections with their headings, prose, and tables."""
    sections: List[Dict[str, Any]] = []
    current: Dict[str, Any] = {
        "anchor_id": "",
        "level": 2,
        "heading": "개요",
        "lines": [],
    }
    pending_anchor = ""

    for line in (body_md or "").split("\n"):
        s = line.strip()
        m_a = ANCHOR_LINE_RE.match(s)
        if m_a:
            pending_anchor = m_a.group(1)
            continue
        m_h = HEADING_RE.match(s)
        if m_h:
            if current["lines"] or current["anchor_id"]:
                sections.append(current)
            current = {
                "anchor_id": pending_anchor,
                "level": len(m_h.group(1)),
                "heading": strip_md_bold(m_h.group(2).strip()),
                "lines": [],
            }
            pending_anchor = ""
            continue
        current["lines"].append(line)

    if current["lines"] or current["anchor_id"]:
        sections.append(current)

    # Extract tables and prose blocks from each section
    for sec in sections:
        tables: List[Dict[str, Any]] = []
        prose: List[str] = []
        buf: List[str] = []

        def flush_table() -> None:
            nonlocal buf
            if not buf:
                return
            header, rows, extra = parse_markdown_table_rows("\n".join(buf))
            if header and rows:
                tables.append({"header": header, "rows": rows})
            prose.extend(extra)
            buf = []

        for ln in sec["lines"]:
            st = ln.strip()
            if st.startswith("|") and st.endswith("|"):
                buf.append(ln)
            else:
                flush_table()
                if st:
                    prose.append(st)
        flush_table()
        sec["tables"] = tables
        sec["prose"] = prose
    return sections


def _find_col(header: List[str], keywords: List[str]) -> Optional[int]:
    for kw in keywords:
        for idx, h in enumerate(header):
            if kw in h:
                return idx
    return None


def _row_dict(header: List[str], row: List[str]) -> Dict[str, str]:
    return {header[i]: (row[i] if i < len(row) else "") for i in range(len(header))}


def _extract_korean_and_native(raw_name: str) -> Tuple[str, str, str]:
    """Parse strings like '빌헬름 카이텔 (Wilhelm Keitel, 1882~1946)' or 'Königsberg (쾨니히스베르크)'."""
    s = strip_md_bold(raw_name or "").strip()
    lifespan = ""
    m_life = re.search(r"(\d{4}(?:\.\d{2})?(?:\.\d{2})?\s*[~–\-]\s*(?:\d{4}(?:\.\d{2})?(?:\.\d{2})?|미상|\?))", s)
    if m_life:
        lifespan = m_life.group(1).strip()

    m_par = re.match(r"^([^\(]+?)\s*\(([^\)]+)\)", s)
    if not m_par:
        return s, s if re.search(r"[A-Za-z]", s) else "", lifespan

    outer = m_par.group(1).strip()
    inner = m_par.group(2).strip()
    # Remove lifespan from inner
    if lifespan:
        inner_clean = re.sub(r",?\s*" + re.escape(lifespan), "", inner).strip(" ,;/")
    else:
        inner_clean = inner

    outer_has_ko = bool(re.search(r"[가-힣]", outer))
    inner_has_ko = bool(re.search(r"[가-힣]", inner_clean))
    outer_has_lat = bool(re.search(r"[A-Za-z]", outer))
    inner_has_lat = bool(re.search(r"[A-Za-z]", inner_clean))

    if outer_has_ko and inner_has_lat and not inner_has_ko:
        return outer, inner_clean, lifespan
    if outer_has_lat and not outer_has_ko and inner_has_ko:
        ko_part = inner_clean.split("/")[0].strip()
        return ko_part, outer, lifespan
    return outer, inner_clean, lifespan


def _extract_archive_ids(text: str) -> List[str]:
    if not text:
        return []
    found = [m.group(0).strip() for m in ARCHIVE_ID_RE.finditer(text)]
    # Deduplicate preserving order
    out: List[str] = []
    for item in found:
        if item not in out:
            out.append(item)
    return out


_PLAN_KEYWORDS = (
    "기획안",
    "계획안",
    "설계안",
    "페이퍼",
    "paper project",
    "미건조",
    "미완성",
    "건조 취소",
    "계획 취소",
    "z계획",
    "계획함",
    "계획 단계",
    "청사진",
    "도면안",
)

_PROTO_KEYWORDS = (
    "시제품",
    "시제기",
    "시제차",
    "시제 ",
    "프로토타입",
    "prototype",
    "실험기",
    "시험기",
    "시험차",
    "목업",
    "mock-up",
    "mockup",
)


def _classify_deployment_status(section_heading: str, row_text: str) -> str:
    row_l = (row_text or "").lower()
    head_l = (section_heading or "").lower()

    # 1. Row-level signals take priority over combined section headings like "시제품 및 설계 기획안"
    row_is_proto = any(k in row_l for k in _PROTO_KEYWORDS)
    row_is_plan = any(k in row_l for k in _PLAN_KEYWORDS)
    if row_is_proto and not row_is_plan:
        return "시제품"
    if row_is_plan:
        return "계획"

    # 2. Fall back to section heading when row text doesn't specify
    head_is_proto = any(k in head_l for k in _PROTO_KEYWORDS)
    head_is_plan = any(k in head_l for k in _PLAN_KEYWORDS)
    if head_is_proto and not head_is_plan:
        return "시제품"
    if head_is_plan:
        return "계획"
    return "제식"


def _parse_cat_01_06_equipment(
    meta: Dict[str, Any], sections: List[Dict[str, Any]]
) -> Dict[str, Any]:
    items: List[Dict[str, Any]] = []
    doc_id = meta["doc_id"]
    cc = meta["country_code"].lower()
    nn = meta["category_no"]
    seq_idx = 0

    for sec in sections:
        heading = sec["heading"]
        anchor_id = sec["anchor_id"]
        for tbl in sec["tables"]:
            header = tbl["header"]
            i_name = _find_col(header, ["기종명", "함급", "함명", "장비명", "무기명", "체계명", "명칭", "모델", "화기명", "주력 기종"])
            if i_name is None:
                continue
            # Skip summary overview tables if they don't look like spec tables and have a dedicated spec table elsewhere?
            # Actually, include spec tables (those with >= 4 cols or having 무장/생산/제원/배수량/성능/특징/아카이브)
            is_spec_table = any(
                any(k in h for k in ("생산", "무장", "성능", "제원", "실전", "배수량", "구경", "아카이브", "운용", "특징", "역할"))
                for h in header
            )
            if not is_spec_table:
                continue

            i_mfg = _find_col(header, ["생산기업", "제작사", "건조사", "개발사", "개발 주체", "설계"])
            i_entry = _find_col(header, ["실전 투입", "취역", "배치", "도입", "시기", "운용 기간"])
            i_specs = _find_col(header, ["주무장", "제원", "성능", "무장", "배수량", "구경"])
            i_prod = _find_col(header, ["생산량", "건조", "척수", "대수", "수량"])
            i_ops = _find_col(header, ["운용국가", "운용", "배치 부대"])
            i_notes = _find_col(header, ["특징", "특이사항", "비고", "역할", "평가"])
            i_photo = _find_col(header, ["아카이브", "사진"])

            for row in tbl["rows"]:
                raw_name = strip_md_bold(row[i_name]).strip() if i_name < len(row) else ""
                if not raw_name or raw_name in ("합계", "총계", "소계"):
                    continue
                seq_idx += 1
                ko_name, native_name, _ = _extract_korean_and_native(raw_name)
                row_joined = " ".join(row)
                dep_status = _classify_deployment_status(heading, row_joined)
                photo_cell = row[i_photo].strip() if i_photo is not None and i_photo < len(row) else ""
                photo_ids = _extract_archive_ids(photo_cell or row_joined)
                ent_id = f"ent-{cc}-{nn}-{seq_idx:03d}-{slugify_ascii(raw_name, 28)}"

                items.append(
                    {
                        "entity_id": ent_id,
                        "entity_type": "equipment",
                        "doc_id": doc_id,
                        "country_slug": meta["country_slug"],
                        "category_no": nn,
                        "section_heading": heading,
                        "anchor_id": anchor_id,
                        "name": raw_name,
                        "display_name": ko_name or raw_name,
                        "native_name": native_name,
                        "deployment_status": dep_status,
                        "manufacturer": row[i_mfg].strip() if i_mfg is not None and i_mfg < len(row) else "",
                        "service_entry": row[i_entry].strip() if i_entry is not None and i_entry < len(row) else "",
                        "specs": row[i_specs].strip() if i_specs is not None and i_specs < len(row) else "",
                        "production_count": row[i_prod].strip() if i_prod is not None and i_prod < len(row) else "",
                        "operators": row[i_ops].strip() if i_ops is not None and i_ops < len(row) else "",
                        "notes": row[i_notes].strip() if i_notes is not None and i_notes < len(row) else "",
                        "archive_photo_raw": photo_cell,
                        "archive_photo_ids": photo_ids,
                        "raw_columns": _row_dict(header, row),
                    }
                )

    status_counts = defaultdict(int)
    for it in items:
        status_counts[it["deployment_status"]] += 1

    return {
        "category_group": "equipment_technology",
        "items": items,
        "summary": {
            "total_items": len(items),
            "by_deployment_status": dict(status_counts),
            "with_confirmed_archive_photo_id": sum(1 for it in items if it["archive_photo_ids"]),
        },
    }


def _parse_cat_07_09_personnel(
    meta: Dict[str, Any], sections: List[Dict[str, Any]]
) -> Dict[str, Any]:
    people: List[Dict[str, Any]] = []
    doc_id = meta["doc_id"]
    cc = meta["country_code"].lower()
    nn = meta["category_no"]
    seq_idx = 0

    for sec in sections:
        heading = sec["heading"]
        anchor_id = sec["anchor_id"]
        for tbl in sec["tables"]:
            header = tbl["header"]
            i_name = _find_col(header, ["성명", "인물명", "이름", "인물"])
            if i_name is None:
                continue
            # Ensure it's a personnel card table, not a top-level grouping index
            is_person_tbl = any(
                any(k in h for k in ("계급", "직책", "보직", "업적", "기여", "생몰", "분야", "연구", "아카이브", "사진"))
                for h in header
            )
            if not is_person_tbl:
                continue

            i_role = _find_col(header, ["계급", "직책", "소속", "분야"])
            i_period = _find_col(header, ["보직 기간", "활동 기간", "재임", "기간"])
            i_ach = _find_col(header, ["기여도", "업적", "핵심 작전", "연구", "성과", "역할"])
            i_inc = _find_col(header, ["사건사고", "전쟁범죄", "논란", "전후", "처우", "특이사항"])
            i_photo = _find_col(header, ["아카이브", "사진", "초상화"])

            for row in tbl["rows"]:
                raw_name = strip_md_bold(row[i_name]).strip() if i_name < len(row) else ""
                if not raw_name or raw_name in ("합계", "총계", "소계"):
                    continue
                seq_idx += 1
                ko_name, native_name, lifespan = _extract_korean_and_native(raw_name)
                photo_cell = row[i_photo].strip() if i_photo is not None and i_photo < len(row) else ""
                photo_ids = _extract_archive_ids(photo_cell or " ".join(row))
                ent_id = f"ent-{cc}-{nn}-{seq_idx:03d}-{slugify_ascii(ko_name or raw_name, 28)}"

                people.append(
                    {
                        "entity_id": ent_id,
                        "entity_type": "person",
                        "doc_id": doc_id,
                        "country_slug": meta["country_slug"],
                        "category_no": nn,
                        "section_heading": heading,
                        "anchor_id": anchor_id,
                        "name": ko_name or raw_name,
                        "raw_name": raw_name,
                        "native_name": native_name,
                        "lifespan": lifespan,
                        "role": row[i_role].strip() if i_role is not None and i_role < len(row) else "",
                        "active_period": row[i_period].strip() if i_period is not None and i_period < len(row) else "",
                        "achievements": row[i_ach].strip() if i_ach is not None and i_ach < len(row) else "",
                        "related_events_and_notes": row[i_inc].strip() if i_inc is not None and i_inc < len(row) else "",
                        "archive_photo_raw": photo_cell,
                        "archive_photo_ids": photo_ids,
                        "raw_columns": _row_dict(header, row),
                    }
                )

    return {
        "category_group": "personnel",
        "items": people,
        "summary": {
            "total_items": len(people),
            "with_confirmed_archive_photo_id": sum(1 for p in people if p["archive_photo_ids"]),
        },
    }


def _classify_video_authenticity(raw_class: str, row_text: str) -> str:
    s = f"{raw_class} {row_text}".lower()
    if any(k in s for k in ("후대 재연", "재연 영상", "재연", "reenactment", "극화", "영화 장면")):
        return "재연"
    if any(k in s for k in ("후대 편집", "편집본", "다큐멘터리 편집", "compilation", "뉴스릴 재편집", "2차 편집")):
        return "후대 편집"
    if any(k in s for k in ("출처 불명", "출처 미상", "미상", "원본 부재", "음성 미존재", "실존 미확인", "unknown")):
        return "출처 불명"
    if any(k in s for k in ("당대 원본", "원본 실사", "당대 실사", "실제 당대", "당대 녹음", "original", "contemporary", "1차")):
        return "당대 원본"
    return "출처 불명"


def _parse_cat_10_videos(
    meta: Dict[str, Any], sections: List[Dict[str, Any]]
) -> Dict[str, Any]:
    videos: List[Dict[str, Any]] = []
    doc_id = meta["doc_id"]
    cc = meta["country_code"].lower()
    nn = meta["category_no"]
    seq_idx = 0

    for sec in sections:
        heading = sec["heading"]
        anchor_id = sec["anchor_id"]
        for tbl in sec["tables"]:
            header = tbl["header"]
            i_title = _find_col(header, ["연설명", "영상명", "사료명", "연설", "제목", "항목"])
            if i_title is None:
                continue
            is_video_tbl = any(
                any(k in h for k in ("연설자", "분류", "진위", "아카이브", "카탈로그", "일자", "검증"))
                for h in header
            )
            if not is_video_tbl:
                continue

            i_date = _find_col(header, ["일자", "일시", "날짜", "장소"])
            i_speaker = _find_col(header, ["연설자", "주체", "발언자"])
            i_cls = _find_col(header, ["자료 분류", "진위", "분류", "유형"])
            i_arch = _find_col(header, ["아카이브", "카탈로그", "식별자", "소장"])
            i_ver = _find_col(header, ["검증 상태", "검증"])
            i_ctx = _find_col(header, ["맥락", "내용", "오인", "비고", "특이"])

            for row in tbl["rows"]:
                raw_title = strip_md_bold(row[i_title]).strip() if i_title < len(row) else ""
                if not raw_title or re.match(r"^(합계|총계|구분)$", raw_title):
                    continue
                seq_idx += 1
                raw_cls = row[i_cls].strip() if i_cls is not None and i_cls < len(row) else ""
                raw_ver = row[i_ver].strip() if i_ver is not None and i_ver < len(row) else ""
                raw_arch = row[i_arch].strip() if i_arch is not None and i_arch < len(row) else ""
                row_joined = " ".join(row)
                cls_norm = _classify_video_authenticity(raw_cls, row_joined)
                human_done = "인적 검토 완료" in raw_ver or "사람 검토 완료" in raw_ver
                arch_ids = _extract_archive_ids(raw_arch or row_joined)
                ent_id = f"ent-{cc}-{nn}-{seq_idx:03d}-{slugify_ascii(raw_title, 28)}"

                videos.append(
                    {
                        "entity_id": ent_id,
                        "entity_type": "speech_video",
                        "doc_id": doc_id,
                        "country_slug": meta["country_slug"],
                        "category_no": nn,
                        "section_heading": heading,
                        "anchor_id": anchor_id,
                        "title": raw_title,
                        "date_place": row[i_date].strip() if i_date is not None and i_date < len(row) else "",
                        "speaker": row[i_speaker].strip() if i_speaker is not None and i_speaker < len(row) else "",
                        "classification": cls_norm,
                        "classification_raw": raw_cls,
                        "archive_id_raw": raw_arch,
                        "archive_ids": arch_ids,
                        "verification_status": raw_ver or "메타데이터 기반(사람 검토 필요)",
                        "needs_human_review": not human_done,
                        "context": row[i_ctx].strip() if i_ctx is not None and i_ctx < len(row) else "",
                        "raw_columns": _row_dict(header, row),
                    }
                )

    cls_counts = defaultdict(int)
    for v in videos:
        cls_counts[v["classification"]] += 1

    return {
        "category_group": "speech_videos",
        "items": videos,
        "summary": {
            "total_items": len(videos),
            "by_classification": dict(cls_counts),
            "needs_human_review_count": sum(1 for v in videos if v["needs_human_review"]),
        },
    }


def _split_place_variants(raw_cell: str) -> Tuple[str, str, List[str]]:
    """Split a place name cell like 'Kaliningrad (칼리닌그라드 / 러시아)' into (primary, country_hint, aliases)."""
    s = strip_md_bold(raw_cell or "").strip()
    if not s or s in ("-", "—", "없음", "해당 없음"):
        return "", "", []

    aliases: List[str] = []
    stop_words = {
        "현", "구", "당시", "독일", "폴란드", "러시아", "프랑스", "영국",
        "미국", "일본", "이탈리아", "소련", "중국", "우크라이나", "벨라루스",
    }

    def add_alias(val: str) -> None:
        v = re.sub(r"\s+", " ", val).strip(" ,;/·[]()")
        if len(v) >= 2 and v not in aliases and v not in stop_words and "(" not in v and ")" not in v:
            aliases.append(v)

    country_hint = ""
    # Split compound entries joined by '&' (e.g. 'Tilsit (틸지트) & Insterburg (인스터부르크)')
    segments = [seg.strip() for seg in re.split(r"\s*&\s*", s) if seg.strip()]
    primary = ""
    for seg_idx, seg in enumerate(segments):
        m_par = re.match(r"^([^\(]+?)\s*\(([^\)]+)\)", seg)
        if m_par:
            outer = m_par.group(1).strip()
            inner = m_par.group(2).strip()
            if seg_idx == 0:
                primary = outer
            for part in re.split(r"[/·,;]", outer):
                add_alias(part)
            inner_parts = [p.strip() for p in re.split(r"[/,;]", inner) if p.strip()]
            if len(inner_parts) >= 2:
                if not country_hint:
                    country_hint = inner_parts[-1]
                for part in inner_parts[:-1]:
                    add_alias(part)
            elif inner_parts:
                add_alias(inner_parts[0])
        else:
            if seg_idx == 0:
                primary = seg
            for part in re.split(r"[/,;]", seg):
                add_alias(part)

    return primary or s, country_hint, aliases


def _parse_cat_11_15_socioeconomic(
    meta: Dict[str, Any], sections: List[Dict[str, Any]]
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    nn = meta["category_no"]
    doc_id = meta["doc_id"]
    cc = meta["country_code"].lower()
    tables_out: List[Dict[str, Any]] = []
    entities: List[Dict[str, Any]] = []
    place_aliases: List[Dict[str, Any]] = []
    seq_idx = 0

    for sec in sections:
        heading = sec["heading"]
        anchor_id = sec["anchor_id"]
        for t_idx, tbl in enumerate(sec["tables"], start=1):
            header = tbl["header"]
            dict_rows = [_row_dict(header, r) for r in tbl["rows"]]
            tables_out.append(
                {
                    "section_heading": heading,
                    "anchor_id": anchor_id,
                    "table_index": t_idx,
                    "header": header,
                    "row_count": len(dict_rows),
                    "rows": dict_rows,
                }
            )

            # Extract entities for cat 11 (military industry companies) and cat 13 (place names)
            if nn == "11":
                i_co = _find_col(header, ["기업명", "기업", "조병창", "공창", "조선소", "업체", "명칭"])
                if i_co is not None:
                    for row in tbl["rows"]:
                        cname = strip_md_bold(row[i_co]).strip() if i_co < len(row) else ""
                        if not cname or cname in ("합계", "총계", "구분"):
                            continue
                        seq_idx += 1
                        ko_n, nat_n, _ = _extract_korean_and_native(cname)
                        entities.append(
                            {
                                "entity_id": f"ent-{cc}-{nn}-{seq_idx:03d}-{slugify_ascii(cname, 28)}",
                                "entity_type": "company",
                                "doc_id": doc_id,
                                "country_slug": meta["country_slug"],
                                "category_no": nn,
                                "section_heading": heading,
                                "anchor_id": anchor_id,
                                "name": cname,
                                "display_name": ko_n or cname,
                                "native_name": nat_n,
                                "raw_columns": _row_dict(header, row),
                            }
                        )
            elif nn == "13":
                i_hist = _find_col(header, ["당시 공식 지명", "당시 독일 공식", "당시 지명", "당시 명칭", "지명", "방어선", "행정구역"])
                i_mod = _find_col(header, ["현대 대응", "현대 지명", "현대 명칭", "현대"])
                i_hist_change = _find_col(header, ["변경 이력", "개명", "독일화", "이력"])
                i_strat = _find_col(header, ["전략적", "중요성", "비고", "역할"])
                if i_hist is not None and i_mod is not None:
                    for row in tbl["rows"]:
                        h_raw = row[i_hist].strip() if i_hist < len(row) else ""
                        m_raw = row[i_mod].strip() if i_mod < len(row) else ""
                        if not h_raw or h_raw in ("합계", "총계", "구분"):
                            continue
                        seq_idx += 1
                        h_primary, _, h_aliases = _split_place_variants(h_raw)
                        m_primary, m_country, m_aliases = _split_place_variants(m_raw)
                        all_aliases = []
                        for a in h_aliases + m_aliases:
                            if a not in all_aliases:
                                all_aliases.append(a)
                        ent_id = f"ent-{cc}-{nn}-{seq_idx:03d}-{slugify_ascii(h_primary or h_raw, 28)}"
                        alias_rec = {
                            "alias_id": ent_id,
                            "country_slug": meta["country_slug"],
                            "country_name": COUNTRY_NAMES_KO.get(meta["country_slug"], meta["country_slug"]),
                            "doc_id": doc_id,
                            "github_path": meta["github_path"],
                            "section_heading": heading,
                            "anchor_id": anchor_id,
                            "historical_raw": h_raw,
                            "historical_primary": h_primary,
                            "modern_raw": m_raw,
                            "modern_primary": m_primary,
                            "modern_country": m_country,
                            "aliases": all_aliases,
                            "change_history": row[i_hist_change].strip() if i_hist_change is not None and i_hist_change < len(row) else "",
                            "strategic_note": row[i_strat].strip() if i_strat is not None and i_strat < len(row) else "",
                        }
                        place_aliases.append(alias_rec)
                        entities.append(
                            {
                                "entity_id": ent_id,
                                "entity_type": "historical_place",
                                "doc_id": doc_id,
                                "country_slug": meta["country_slug"],
                                "category_no": nn,
                                "section_heading": heading,
                                "anchor_id": anchor_id,
                                "name": h_raw,
                                "display_name": h_primary or h_raw,
                                "native_name": m_primary or m_raw,
                                "aliases": all_aliases,
                            }
                        )

    return (
        {
            "category_group": "socioeconomic_geography",
            "tables": tables_out,
            "items": entities,
            "summary": {
                "total_tables": len(tables_out),
                "total_rows": sum(t["row_count"] for t in tables_out),
                "total_items": len(entities),
                "place_aliases_extracted": len(place_aliases),
            },
        },
        place_aliases,
    )


def parse_and_validate_scale_score(raw_val: str) -> Tuple[Optional[int], bool]:
    """Strictly parse a facility scale_score into int (1..10) or None.

    Returns (score_or_none, is_valid).
    """
    s = strip_md_bold(raw_val or "").strip()
    low = s.lower()
    if not s or low in ("null", "none", "n/a", "-", "—", "–", "미확정", "평가 보류", "산정 불가", "해당 없음"):
        return None, True
    if "null" in low:
        return None, True

    # Pure integer or integer followed by 점 / parenthetical annotation e.g. '9', '7점', '1 (완파)'
    m = re.match(r"^(-?\d+)(?:\s*점|\s*\([^\)]*\)|\s*/\s*10)?$", s)
    if m:
        val = int(m.group(1))
        if 1 <= val <= 10:
            return val, True
        return val, False

    # Fallback: check if starts with a number followed by slash/space description (e.g. '3 (잔존)')
    m2 = re.match(r"^(\d+)\s*(?:점)?\s*(?:\(|\[|/|—|-)", s)
    if m2:
        val = int(m2.group(1))
        if 1 <= val <= 10:
            return val, True
        return val, False

    return None, False


def _parse_cat_16_19_facilities(
    meta: Dict[str, Any], sections: List[Dict[str, Any]]
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    facilities: List[Dict[str, Any]] = []
    validation_errors: List[Dict[str, Any]] = []
    doc_id = meta["doc_id"]
    cc = meta["country_code"].lower()
    nn = meta["category_no"]
    seq_idx = 0

    for sec in sections:
        heading = sec["heading"]
        anchor_id = sec["anchor_id"]
        for tbl in sec["tables"]:
            header = tbl["header"]
            # Find score column(s)
            score_cols = [
                (idx, h)
                for idx, h in enumerate(header)
                if ("점수" in h or "규모(1~10)" in h or "scale" in h.lower())
                and "변동" not in h
                and "근거" not in h
                and "사유" not in h
            ]
            if not score_cols:
                continue

            i_name = _find_col(header, ["공업단지명", "단지명", "기지명", "시설명", "군항", "항구", "거점명", "명칭"])
            if i_name is None:
                # Fallback to col 1 if col 0 is 순번/번호, else col 0
                i_name = 1 if (header and any(k in header[0] for k in ("순번", "번호", "코드", "No"))) else 0
            i_loc = _find_col(header, ["당시 명칭", "현대 지명", "위치", "좌표", "지명"])
            i_func = _find_col(header, ["기능", "임무", "주 생산", "대표 기업", "전력"])
            i_cap = _find_col(header, ["규모", "생산 능력", "수용", "인프라", "파괴", "가동"])
            i_op = _find_col(header, ["운영 시기", "운용 시기", "운영", "시기"])
            i_basis = _find_col(header, ["근거", "변동", "사유"])

            # For cat 17, there are often TWO score columns: opening score (e.g. 1939-09 점수) and ending score (e.g. 1945-05 점수)
            primary_score_idx = score_cols[-1][0]
            start_score_idx = score_cols[0][0] if len(score_cols) >= 2 else None

            for row in tbl["rows"]:
                raw_name = strip_md_bold(row[i_name]).strip() if i_name < len(row) else ""
                if not raw_name or re.match(r"^(합계|총계|소계|평균|비고|구분)$", raw_name):
                    continue
                # Skip rubric-definition legend rows (e.g., '9~10점 (초대형 핵심 중추)')
                if re.search(r"\d+\s*~\s*\d+\s*점", raw_name):
                    continue
                score_raw = row[primary_score_idx].strip() if primary_score_idx < len(row) else ""
                if re.search(r"^\d+\s*~\s*\d+", score_raw):
                    continue

                score_val, is_valid = parse_and_validate_scale_score(score_raw)
                if not is_valid:
                    validation_errors.append(
                        {
                            "doc_id": doc_id,
                            "facility": raw_name,
                            "column": header[primary_score_idx],
                            "raw_value": score_raw,
                            "message": f"Invalid scale_score '{score_raw}' in {doc_id} for '{raw_name}' (must be int 1..10 or null)",
                        }
                    )

                start_score_val: Optional[int] = None
                if start_score_idx is not None and start_score_idx < len(row):
                    s_raw = row[start_score_idx].strip()
                    s_val, s_valid = parse_and_validate_scale_score(s_raw)
                    if not s_valid:
                        validation_errors.append(
                            {
                                "doc_id": doc_id,
                                "facility": raw_name,
                                "column": header[start_score_idx],
                                "raw_value": s_raw,
                                "message": f"Invalid opening scale_score '{s_raw}' in {doc_id} for '{raw_name}'",
                            }
                        )
                    else:
                        start_score_val = s_val

                seq_idx += 1
                ko_n, nat_n, _ = _extract_korean_and_native(raw_name)
                loc_raw = row[i_loc].strip() if i_loc is not None and i_loc < len(row) else ""
                ent_id = f"ent-{cc}-{nn}-{seq_idx:03d}-{slugify_ascii(ko_n or raw_name, 28)}"

                facilities.append(
                    {
                        "entity_id": ent_id,
                        "entity_type": "facility",
                        "doc_id": doc_id,
                        "country_slug": meta["country_slug"],
                        "category_no": nn,
                        "section_heading": heading,
                        "anchor_id": anchor_id,
                        "name": raw_name,
                        "display_name": ko_n or raw_name,
                        "native_name": nat_n or loc_raw.split("/")[0].strip(),
                        "location": loc_raw,
                        "function": row[i_func].strip() if i_func is not None and i_func < len(row) else "",
                        "capacity": row[i_cap].strip() if i_cap is not None and i_cap < len(row) else "",
                        "operating_period": row[i_op].strip() if i_op is not None and i_op < len(row) else "",
                        "scale_score": score_val,
                        "scale_score_raw": score_raw,
                        "opening_scale_score": start_score_val,
                        "score_delta": (
                            (score_val - start_score_val)
                            if (score_val is not None and start_score_val is not None)
                            else None
                        ),
                        "rubric_basis": row[i_basis].strip() if i_basis is not None and i_basis < len(row) else "",
                        "raw_columns": _row_dict(header, row),
                    }
                )

    scored = [f["scale_score"] for f in facilities if f["scale_score"] is not None]
    nulls = sum(1 for f in facilities if f["scale_score"] is None)

    return (
        {
            "category_group": "facilities_rubric",
            "items": facilities,
            "summary": {
                "total_facilities": len(facilities),
                "scored_count": len(scored),
                "null_score_count": nulls,
                "min_score": min(scored) if scored else None,
                "max_score": max(scored) if scored else None,
                "scale_score_errors": len(validation_errors),
            },
        },
        validation_errors,
    )


def _classify_doctrine_section(heading: str) -> str:
    h = (heading or "").lower()
    if any(k in h for k in ("실패", "한계", "결함", "파탄", "약점")):
        return "failure_cases"
    if any(k in h for k in ("괴리", "수정", "변질", "학습", "비교")):
        return "theory_vs_practice_gap"
    if any(k in h for k in ("성공", "적용 사례", "실제 작전", "실전")):
        return "combat_application"
    if any(k in h for k in ("지휘", "훈련", "양성", "편제", "체계")):
        return "command_and_training"
    if any(k in h for k in ("교범", "사상", "이론", "철학")):
        return "doctrine_theory"
    return "general"


def _parse_cat_20_22_doctrine(
    meta: Dict[str, Any], sections: List[Dict[str, Any]]
) -> Dict[str, Any]:
    structured_secs: List[Dict[str, Any]] = []
    bucket_counts = defaultdict(int)

    for sec in sections:
        role = _classify_doctrine_section(sec["heading"])
        bucket_counts[role] += 1
        structured_secs.append(
            {
                "anchor_id": sec["anchor_id"],
                "level": sec["level"],
                "heading": sec["heading"],
                "section_role": role,
                "prose_paragraphs": len(sec["prose"]),
                "tables": [
                    {
                        "header": t["header"],
                        "row_count": len(t["rows"]),
                        "rows": [_row_dict(t["header"], r) for r in t["rows"]],
                    }
                    for t in sec["tables"]
                ],
                "summary_excerpt": " ".join(sec["prose"][:2])[:300],
            }
        )

    return {
        "category_group": "military_doctrine",
        "sections": structured_secs,
        "items": [],
        "summary": {
            "total_sections": len(structured_secs),
            "by_role": dict(bucket_counts),
            "total_tables": sum(len(s["tables"]) for s in structured_secs),
        },
    }


def _build_start_vs_end_comparison(
    country_slug: str,
    cat16_items: List[Dict[str, Any]],
    cat17_items: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Build opening (16) vs ending (17) industrial comparison metadata for one country."""
    start_by_norm: Dict[str, Dict[str, Any]] = {}
    for f in cat16_items:
        key = slugify_ascii(f["display_name"], 32)
        start_by_norm[key] = f

    pairs: List[Dict[str, Any]] = []
    matched_start_keys = set()
    for f_end in cat17_items:
        key = slugify_ascii(f_end["display_name"], 32)
        f_start = start_by_norm.get(key)
        start_score = f_end.get("opening_scale_score")
        if f_start is not None:
            matched_start_keys.add(key)
            if start_score is None:
                start_score = f_start.get("scale_score")
        end_score = f_end.get("scale_score")
        delta = (end_score - start_score) if (end_score is not None and start_score is not None) else None
        pairs.append(
            {
                "facility_name": f_end["display_name"],
                "start_entity_id": f_start["entity_id"] if f_start else None,
                "end_entity_id": f_end["entity_id"],
                "start_score": start_score,
                "end_score": end_score,
                "delta": delta,
                "matched_in_cat16": f_start is not None,
            }
        )

    return {
        "country_slug": country_slug,
        "cat16_count": len(cat16_items),
        "cat17_count": len(cat17_items),
        "matched_pairs_count": sum(1 for p in pairs if p["matched_in_cat16"]),
        "facilities": pairs,
    }


def run_stage3_extract(
    merged_outputs: List[Dict[str, Any]],
    repo_root: str | Path = REPO_ROOT,
) -> Dict[str, Any]:
    """Run Stage B3 category-group parsers across all merged Track B documents."""
    root = Path(repo_root)
    ensure_workspace_dirs(root)

    all_entities: List[Dict[str, Any]] = []
    all_place_aliases: List[Dict[str, Any]] = []
    all_scale_errors: List[Dict[str, Any]] = []
    full_jsons: List[Dict[str, Any]] = []
    facilities_by_country: Dict[str, Dict[str, List[Dict[str, Any]]]] = defaultdict(lambda: {"16": [], "17": []})

    # First pass: parse every document
    parsed_records: List[Tuple[Dict[str, Any], Dict[str, Any]]] = []
    for item in merged_outputs:
        base_fj = item["base_full_json"]
        meta = base_fj["meta"]
        nn = str(meta["category_no"]).zfill(2)
        nn_int = int(nn)
        sections = split_body_into_sections(base_fj["body_markdown"])

        if 1 <= nn_int <= 6:
            structured = _parse_cat_01_06_equipment(meta, sections)
        elif 7 <= nn_int <= 9:
            structured = _parse_cat_07_09_personnel(meta, sections)
        elif nn_int == 10:
            structured = _parse_cat_10_videos(meta, sections)
        elif 11 <= nn_int <= 15:
            structured, aliases = _parse_cat_11_15_socioeconomic(meta, sections)
            all_place_aliases.extend(aliases)
        elif 16 <= nn_int <= 19:
            structured, s_errs = _parse_cat_16_19_facilities(meta, sections)
            all_scale_errors.extend(s_errs)
            if nn in ("16", "17"):
                facilities_by_country[meta["country_slug"]][nn] = structured["items"]
        else:
            structured = _parse_cat_20_22_doctrine(meta, sections)

        parsed_records.append((base_fj, structured))

    if all_scale_errors:
        lines = [f"  - {e['message']}" for e in all_scale_errors[:20]]
        raise ScaleScoreValidationError(
            f"Stage B3 scale_score validation FAILED ({len(all_scale_errors)} error(s)):\n" + "\n".join(lines)
        )

    # Build 16 vs 17 industrial comparison metadata per country
    comparisons_by_country: Dict[str, Dict[str, Any]] = {}
    for c_slug, fdict in facilities_by_country.items():
        if fdict["16"] or fdict["17"]:
            comparisons_by_country[c_slug] = _build_start_vs_end_comparison(c_slug, fdict["16"], fdict["17"])

    # Second pass: attach comparison metadata to cat 16/17 JSONs, write full_json, populate entities_index
    for base_fj, structured in parsed_records:
        meta = base_fj["meta"]
        c_slug = meta["country_slug"]
        nn = str(meta["category_no"]).zfill(2)
        if nn in ("16", "17") and c_slug in comparisons_by_country:
            structured["industrial_start_vs_end_comparison"] = comparisons_by_country[c_slug]

        full_json = {
            **base_fj,
            "structured": structured,
        }
        full_jsons.append(full_json)

        rel_json = Path(meta["github_path"]).with_suffix(".json")
        out_json_path = root / "data" / "track_b" / "full_json" / rel_json
        out_json_path.parent.mkdir(parents=True, exist_ok=True)
        out_json_path.write_text(json.dumps(full_json, ensure_ascii=False, indent=2), encoding="utf-8")

        for ent in structured.get("items", []):
            all_entities.append(
                {
                    "entity_id": ent["entity_id"],
                    "entity_type": ent["entity_type"],
                    "doc_id": meta["doc_id"],
                    "country_slug": c_slug,
                    "country_name": COUNTRY_NAMES_KO.get(c_slug, c_slug),
                    "category_no": nn,
                    "github_path": meta["github_path"],
                    "anchor_id": ent.get("anchor_id", ""),
                    "name": ent.get("display_name") or ent.get("name") or ent.get("title", ""),
                    "native_name": ent.get("native_name", ""),
                    "deployment_status": ent.get("deployment_status"),
                    "scale_score": ent.get("scale_score"),
                    "archive_photo_ids": ent.get("archive_photo_ids") or ent.get("archive_ids") or [],
                    "needs_human_review": ent.get("needs_human_review"),
                }
            )

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # Write data/track_b/entities_index.json
    by_type = defaultdict(int)
    for e in all_entities:
        by_type[e["entity_type"]] += 1

    entities_index = {
        "generated_at": now_iso,
        "pipeline_version": PIPELINE_VERSION,
        "total_entities": len(all_entities),
        "by_type": dict(by_type),
        "industrial_comparisons": comparisons_by_country,
        "entities": all_entities,
    }
    (root / "data" / "track_b" / "entities_index.json").write_text(
        json.dumps(entities_index, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Write data/track_b/place_aliases.json (including reverse lookup map)
    alias_lookup: Dict[str, List[str]] = defaultdict(list)
    for rec in all_place_aliases:
        for al in rec["aliases"]:
            k = al.lower()
            if rec["alias_id"] not in alias_lookup[k]:
                alias_lookup[k].append(rec["alias_id"])

    place_aliases_payload = {
        "generated_at": now_iso,
        "pipeline_version": PIPELINE_VERSION,
        "total_entries": len(all_place_aliases),
        "total_unique_alias_keys": len(alias_lookup),
        "entries": all_place_aliases,
        "lookup": dict(alias_lookup),
    }
    (root / "data" / "track_b" / "place_aliases.json").write_text(
        json.dumps(place_aliases_payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    return {
        "full_jsons": full_jsons,
        "entities_index": entities_index,
        "place_aliases": place_aliases_payload,
        "scale_score_errors": all_scale_errors,
    }
