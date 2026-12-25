"""Markdown parsing, section splitting, verification-block parsing, and hashing.

Directly inherits and generalizes the Colab Pipeline A v1.3 specification so Track B
and Track A share 100% identical normalization, SHA-256 hashing, 3-block verification
parsing, ID expansion, and YAML frontmatter serialization.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import defaultdict
from typing import Any, Dict, List, Optional, Tuple

PIPELINE_VERSION = "2.0-v1.3-compat"
SHA256_BASIS = "cleaned_markdown"

PART_PATTERN = re.compile(r"^(?P<base>.+?)(?:[_\-\s]*part\s*(?P<part>\d+))$", re.IGNORECASE)

INLINE_REVIEW_PATTERNS = [
    (re.compile(r"\[검증\s*상태\s*:\s*([^\]]+)\]"), "verification_tag"),
    (re.compile(r"(?:추후|향후)?\s*(?:원문|1차\s*사료|아카이브)\s*(?:대조|확인|검증)\s*필요"), "primary_source_check"),
    (re.compile(r"(?:사람|수동)\s*검토\s*필요"), "manual_review"),
    (re.compile(r"미검증(?:\s*항목|\s*수치)?"), "unverified_note"),
]

_VERIFY_START_RE = re.compile(
    r"^#{1,4}\s*\*{0,2}(?:\d+(?:\.\d+)?\.?\s*)?"
    r"(?:공통\s*하단\s*검증\s*블록|\[?\s*출처\s*및\s*사료\s*검증\s*\]?)",
    re.IGNORECASE,
)

_VERIFY_SUB_RE = re.compile(
    r"^#{1,4}\s*\*{0,2}(?:\d+(?:\.\d+)?\.?\s*)?\[?\s*"
    r"(출처\s*및\s*사료\s*검증|수치[·\.\s/]*사료\s*불일치\s*분석|미해결\s*과제\s*및\s*검증\s*필요\s*항목)\s*\]?",
    re.IGNORECASE,
)


def sha256_short(text: str) -> str:
    """Unified v1.3 hash: first 16 hex chars of SHA-256 over cleaned_markdown."""
    return hashlib.sha256((text or "").encode("utf-8")).hexdigest()[:16]


def norm_char_count(text: str) -> int:
    """Count pure content characters (alphanumeric + Hangul + Hanja), excluding markup."""
    return len(re.findall(r"[0-9A-Za-z가-힣\u4E00-\u9FFF]", text or ""))


def strip_md_bold(s: str) -> str:
    return re.sub(r"\*\*(.*?)\*\*", r"\1", s or "").strip()


def matches_filter(base_key: str, filter_keyword: str) -> bool:
    """Match single or comma-separated filter keywords (empty matches all)."""
    fk = (filter_keyword or "").strip()
    if not fk:
        return True
    tokens = [t.strip().lower() for t in fk.split(",") if t.strip()]
    target = (base_key or "").lower()
    return any(tok in target for tok in tokens)


def group_parts(file_list: List[Dict[str, Any]], group_key_field: str) -> Dict[Tuple[str, str], List[Dict[str, Any]]]:
    """Group _part1, _part2... records into one canonical base document sorted numerically."""
    groups: Dict[Tuple[str, str], List[Dict[str, Any]]] = defaultdict(list)
    for f in file_list:
        title = f["title"]
        m = PART_PATTERN.match(title)
        if m:
            base = m.group("base").strip()
            part_num = int(m.group("part"))
        else:
            base = title
            part_num = 0
        key = (f[group_key_field], base)
        groups[key].append({**f, "base": base, "part_num": part_num})

    sorted_groups: Dict[Tuple[str, str], List[Dict[str, Any]]] = {}
    for key in sorted(groups.keys()):
        sorted_groups[key] = sorted(groups[key], key=lambda x: (x["part_num"], x["title"]))
    return sorted_groups


def clean_gdocs_markdown(raw_md: str) -> str:
    """Losslessly normalize Google Docs Markdown escapes, trailing spaces, and empty table headers."""
    text = (raw_md or "").replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\u00a0", " ").replace("\u200b", "")
    # Normalize common Google Docs markdown backslash escapes (keeping escaped pipes `\|` intact)
    text = re.sub(r"\\([\[\]~_\.\-\(\)\*#\+!])", r"\1", text)
    text = re.sub(r"\\([\[\]~_\.\-\(\)\*])", r"\1", text)

    lines = [line.rstrip() for line in text.split("\n")]
    fixed_lines: List[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if (
            i + 2 < len(lines)
            and re.match(r"^\|\s*(\|\s*)+$", line.strip())
            and re.match(r"^\|[\s:\-\|]+\|$", lines[i + 1].strip())
            and lines[i + 2].strip().startswith("|")
        ):
            fixed_lines.append(lines[i + 2])
            fixed_lines.append(lines[i + 1])
            i += 3
            continue
        fixed_lines.append(line)
        i += 1
    return "\n".join(fixed_lines)


def expand_source_ids(text: str) -> List[str]:
    """Extract and expand source ID ranges (e.g. P1-S1~S3 -> ['P1-S1', 'P1-S2', 'P1-S3'])."""
    found: List[str] = []
    seen = set()

    def add_id(sid: str) -> None:
        if sid not in seen:
            seen.add(sid)
            found.append(sid)

    if not text:
        return found

    range_re = re.compile(r"(P\d+-)?S(\d+)\s*[~～\-]\s*(?:(?:P\d+-)?S)?(\d+)", re.IGNORECASE)
    for m in range_re.finditer(text):
        prefix = (m.group(1) or "").upper()
        s_num, e_num = int(m.group(2)), int(m.group(3))
        if s_num <= e_num and (e_num - s_num) <= 50:
            for k in range(s_num, e_num + 1):
                add_id(f"{prefix}S{k}")

    remaining = range_re.sub(" ", text)
    single_re = re.compile(r"(P\d+-)?S(\d+)\b", re.IGNORECASE)
    for m in single_re.finditer(remaining):
        prefix = (m.group(1) or "").upper()
        add_id(f"{prefix}S{int(m.group(2))}")

    return found


def expand_issue_ids(text: str) -> List[str]:
    """Extract and expand issue ID ranges (e.g. ISS-079~081 -> ['ISS-079', 'ISS-080', 'ISS-081'])."""
    found: List[str] = []
    seen = set()

    def add_id(iid: str) -> None:
        if iid not in seen:
            seen.add(iid)
            found.append(iid)

    if not text:
        return found

    range_re = re.compile(r"(ISSUE|ISS)-(\d+)\s*[~～\-]\s*(?:(?:ISSUE|ISS)-)?(\d+)", re.IGNORECASE)
    for m in range_re.finditer(text):
        prefix = m.group(1).upper()
        s_str, e_str = m.group(2), m.group(3)
        width = max(len(s_str), 3)
        s_num, e_num = int(s_str), int(e_str)
        if s_num <= e_num and (e_num - s_num) <= 100:
            for k in range(s_num, e_num + 1):
                add_id(f"{prefix}-{k:0{width}d}")

    remaining = range_re.sub(" ", text)
    single_re = re.compile(r"\b(ISSUE|ISS)-(\d+)\b", re.IGNORECASE)
    for m in single_re.finditer(remaining):
        prefix = m.group(1).upper()
        num_str = m.group(2)
        add_id(f"{prefix}-{num_str}")

    return found


def split_md_table_line(s: str) -> List[str]:
    """Split a Markdown table row into cells while respecting escaped pipes (\\|)."""
    inner = s.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|") and not inner.endswith(r"\|"):
        inner = inner[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", inner)]


def parse_markdown_table_rows(section_text: str) -> Tuple[Optional[List[str]], List[List[str]], List[str]]:
    """Extract (header, data_rows, extra_lines) from a Markdown section containing a table."""
    lines = (section_text or "").split("\n")
    header: Optional[List[str]] = None
    data_rows: List[List[str]] = []
    extra_lines: List[str] = []

    for line in lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith("|") and s.endswith("|"):
            if re.match(r"^\|[\s:\-\|]+\|$", s):
                continue
            cells = split_md_table_line(s)
            if header is None:
                header = [strip_md_bold(c) for c in cells]
            else:
                cleaned_cells = [strip_md_bold(c) for c in cells]
                if cleaned_cells == header:
                    continue
                if len(cells) > len(header):
                    merged_last = " / ".join(cells[len(header) - 1 :])
                    cells = cells[: len(header) - 1] + [merged_last]
                elif len(cells) < len(header):
                    cells = cells + [""] * (len(header) - len(cells))
                data_rows.append(cells)
        else:
            extra_lines.append(line)
    return header, data_rows, extra_lines


def build_markdown_table(header: Optional[List[str]], rows: List[List[str]]) -> str:
    """Safely serialize a Markdown table escaping internal pipes to avoid column drift."""
    if not header or not rows:
        return ""
    col_n = len(header)

    def esc_cell(val: Any) -> str:
        return re.sub(r"(?<!\\)\|", r"\\|", str(val or "").replace("\n", " ")).strip()

    out = [
        "| " + " | ".join(esc_cell(h) for h in header) + " |",
        "| " + " | ".join([":---"] * col_n) + " |",
    ]
    for r in rows:
        if len(r) > col_n:
            safe_r = list(r[: col_n - 1]) + [" / ".join(r[col_n - 1 :])]
        elif len(r) < col_n:
            safe_r = list(r) + [""] * (col_n - len(r))
        else:
            safe_r = list(r)
        out.append("| " + " | ".join(esc_cell(c) for c in safe_r) + " |")
    return "\n".join(out)


def check_table_column_consistency(md_text: str) -> List[Dict[str, Any]]:
    """Audit every Markdown table in md_text for mismatched column counts."""
    mismatches: List[Dict[str, Any]] = []
    lines = (md_text or "").split("\n")
    in_table = False
    expected_cols = 0
    table_start = 0

    for idx, line in enumerate(lines, start=1):
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            cols = len(split_md_table_line(s))
            if not in_table:
                in_table = True
                expected_cols = cols
                table_start = idx
            elif cols != expected_cols:
                mismatches.append(
                    {
                        "line": idx,
                        "table_start": table_start,
                        "expected_cols": expected_cols,
                        "actual_cols": cols,
                        "preview": s[:120],
                    }
                )
        else:
            in_table = False
            expected_cols = 0
    return mismatches


def split_doc_sections(md_text: str) -> Tuple[str, str, str]:
    """Losslessly partition a single part document into (meta_block, body_block, verify_block)."""
    lines = (md_text or "").split("\n")
    n = len(lines)

    # Locate the verification block start (prefer the last match if a TOC mentions it near top)
    verify_candidates = [idx for idx, line in enumerate(lines) if _VERIFY_START_RE.match(line.strip())]
    verify_idx = n
    if verify_candidates:
        # Pick the first candidate that appears in the latter half OR any candidate if only one
        for cand in verify_candidates:
            if cand >= max(3, int(n * 0.2)):
                verify_idx = cand
                break
        if verify_idx == n:
            verify_idx = verify_candidates[-1]

    meta_end_idx = 0
    in_meta = False
    seen_meta_table = False
    for idx in range(verify_idx):
        stripped = lines[idx].strip()
        if re.match(r"^#{1,3}\s*\*{0,2}(?:0\.?\s*)?메타데이터", stripped):
            in_meta = True
            continue
        if in_meta:
            if stripped.startswith("|") and stripped.endswith("|"):
                seen_meta_table = True
                continue
            if re.match(r"^#{1,3}\s+", stripped) and not re.match(
                r"^#{1,3}\s*\*{0,2}(?:0\.?\s*)?메타데이터", stripped
            ):
                meta_end_idx = idx
                break
            if seen_meta_table and stripped and not stripped.startswith("|") and not stripped.startswith("---"):
                # Non-table prose after metadata table without heading
                meta_end_idx = idx
                break

    if meta_end_idx == 0:
        for idx in range(verify_idx):
            stripped = lines[idx].strip()
            if re.match(r"^#\s*\*{0,2}\[?\d{4}-\d{2}", stripped) or re.match(
                r"^#{1,2}\s*\*{0,2}1\.", stripped
            ):
                meta_end_idx = idx
                break

    meta_text = "\n".join(lines[:meta_end_idx]).strip()
    body_text = "\n".join(lines[meta_end_idx:verify_idx]).strip()
    verify_text = "\n".join(lines[verify_idx:]).strip()
    return meta_text, body_text, verify_text


def parse_meta_block(meta_text: str) -> Dict[str, Any]:
    """Extract standard metadata fields from top metadata table (Track A & Track B)."""
    info: Dict[str, Any] = {
        "title": "",
        "seq": None,
        "country_raw": "",
        "category_raw": "",
        "github_path": "",
        "last_modified": "",
        "status": "",
        "sub_stage": "",
        "part_info": "",
        "linked_docs": [],
        "raw_table": {},
    }
    if not meta_text:
        return info

    for line in meta_text.split("\n"):
        s = line.strip()
        if s.startswith("# ") and "메타데이터" not in s:
            info["title"] = strip_md_bold(s[2:].strip())
            break

    _, rows, _ = parse_markdown_table_rows(meta_text)
    for r in rows:
        if len(r) >= 2:
            k = strip_md_bold(r[0])
            v = r[1].strip()
            info["raw_table"][k] = v
            if "순번" in k:
                m_seq = re.search(r"\d+", v)
                if m_seq:
                    info["seq"] = int(m_seq.group(0))
            elif "국가" in k and not info["country_raw"]:
                info["country_raw"] = v
            elif "카테고리" in k and not info["category_raw"]:
                info["category_raw"] = v
            elif "GitHub" in k or "상대" in k or "대응 경로" in k:
                info["github_path"] = strip_md_bold(v)
            elif "최종 수정일" in k or "수정일" in k:
                m_date = re.search(r"\d{4}-\d{2}-\d{2}", v)
                if m_date:
                    info["last_modified"] = m_date.group(0)
            elif "문서 상태" in k or k == "상태":
                info["status"] = strip_md_bold(v)
            elif "하위" in k and "단계" in k:
                info["sub_stage"] = v
            elif "파트" in k and "구분" in k:
                info["part_info"] = v
            if "연결" in k or "링크" in k or "http" in v:
                for label, url in re.findall(r"\[([^\]]+)\]\((https?://[^\)]+)\)", v):
                    info["linked_docs"].append({"label": label.strip(), "url": url.strip()})
    return info


def parse_verification_block(verify_text: str, part_prefix: str = "") -> Dict[str, Any]:
    """Losslessly split the 3-part verification block into sources, discrepancies, issues, extras.

    If part_prefix (e.g. 'P1-') is supplied and a source row ID is bare 'S1', prefixes it
    deterministically as 'P1-S1' while preserving already-prefixed IDs ('P1-S1').
    """
    result: Dict[str, Any] = {
        "sources_header": None,
        "sources_rows": [],
        "discrepancies_header": None,
        "discrepancies_rows": [],
        "issues_lines": [],
        "extra_notes": [],
    }
    if not (verify_text or "").strip():
        return result

    lines = verify_text.split("\n")
    current_sec: Optional[str] = None
    buckets: Dict[str, List[str]] = defaultdict(list)

    for line in lines:
        s = line.strip()
        if re.match(r"^#{1,4}\s*\*{0,2}(?:\d+\.?\s*)?공통\s*하단\s*검증\s*블록", s):
            continue
        m = _VERIFY_SUB_RE.match(s)
        if m:
            label = m.group(1)
            if "출처" in label:
                current_sec = "sources"
            elif "불일치" in label:
                current_sec = "discrepancies"
            elif "미해결" in label:
                current_sec = "issues"
            continue
        if current_sec:
            buckets[current_sec].append(line)
        elif s:
            buckets["extra"].append(line)

    if buckets["sources"]:
        h, rows, ext = parse_markdown_table_rows("\n".join(buckets["sources"]))
        if part_prefix:
            prefixed_rows: List[List[str]] = []
            for r in rows:
                r_copy = list(r)
                if r_copy:
                    sid = strip_md_bold(r_copy[0]).strip()
                    if re.match(r"^S\d+$", sid, re.IGNORECASE):
                        r_copy[0] = f"{part_prefix}{sid.upper()}"
                prefixed_rows.append(r_copy)
            rows = prefixed_rows
        result["sources_header"] = h
        result["sources_rows"] = rows
        result["extra_notes"].extend(ext)

    if buckets["discrepancies"]:
        h, rows, ext = parse_markdown_table_rows("\n".join(buckets["discrepancies"]))
        result["discrepancies_header"] = h
        result["discrepancies_rows"] = rows
        result["extra_notes"].extend(ext)

    if buckets["issues"]:
        for l in buckets["issues"]:
            if l.strip():
                result["issues_lines"].append(l.strip())

    result["extra_notes"].extend([l for l in buckets["extra"] if l.strip()])
    return result


def demote_headings_if_h1_present(md_text: str) -> str:
    """Demote all headings by one level if any H1 exists, ensuring a single H1 in merged docs."""
    lines = (md_text or "").split("\n")
    has_h1 = any(re.match(r"^#\s+", l.strip()) for l in lines)
    if not has_h1:
        return md_text
    out: List[str] = []
    for l in lines:
        m = re.match(r"^(#{1,5})(\s+)(.*)$", l)
        if m:
            hashes, sp, rest = m.group(1), m.group(2), m.group(3)
            rest_clean = re.sub(r"^\*\*(.*)\*\*$", r"\1", rest.strip())
            out.append(f"{hashes}#{sp}{rest_clean}")
        else:
            out.append(l)
    return "\n".join(out)


def detect_inline_flags(text: str) -> List[Dict[str, str]]:
    """Detect inline review / primary-source verification flags in body text."""
    flags: List[Dict[str, str]] = []
    if not text:
        return flags
    for pat, kind in INLINE_REVIEW_PATTERNS:
        for m in pat.finditer(text):
            snippet = text[max(0, m.start() - 35) : min(len(text), m.end() + 45)].strip()
            flags.append({"kind": kind, "match": m.group(0), "snippet": snippet})
    return flags


def is_source_unverified(read_status: str) -> bool:
    s = (read_status or "").strip()
    if not s:
        return True
    if "원문 열람" in s and "미" not in s and "불가" not in s and "제한" not in s:
        return False
    return True


def detect_doc_issue_status(raw_line: str) -> str:
    """Infer issue status from document-level inline markers."""
    if re.search(r"(?:(?<!미)해결\s*완료|\[해결\]|\bresolved\b)", raw_line, re.IGNORECASE):
        return "resolved"
    if re.search(r"(?:\[보류\]|보류\s*처리|\bdeferred\b|\bhold\b)", raw_line, re.IGNORECASE):
        return "hold"
    return "open"


def format_yaml_frontmatter(meta_dict: Dict[str, Any]) -> str:
    """Deterministic YAML frontmatter serializer (Colab v1.3 compatible)."""
    lines = ["---"]
    for k, v in meta_dict.items():
        if v is None:
            lines.append(f"{k}: null")
        elif isinstance(v, list):
            if not v:
                lines.append(f"{k}: []")
            elif isinstance(v[0], dict):
                lines.append(f"{k}:")
                for item in v:
                    first = True
                    for ik, iv in item.items():
                        prefix = "  - " if first else "    "
                        first = False
                        lines.append(f"{prefix}{ik}: {json.dumps(iv, ensure_ascii=False)}")
            elif all(isinstance(x, str) for x in v) and len(v) <= 15 and sum(len(x) for x in v) < 160:
                lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
            else:
                lines.append(f"{k}:")
                for x in v:
                    lines.append(f"  - {json.dumps(x, ensure_ascii=False)}")
        elif isinstance(v, bool):
            lines.append(f"{k}: {'true' if v else 'false'}")
        elif isinstance(v, (int, float)):
            lines.append(f"{k}: {json.dumps(v)}")
        else:
            lines.append(f"{k}: {json.dumps(str(v), ensure_ascii=False)}")
    lines.append("---")
    return "\n".join(lines)


def parse_yaml_frontmatter(md_text: str) -> Tuple[Dict[str, Any], str]:
    """Parse leading YAML frontmatter from a Markdown document, returning (meta, body)."""
    import yaml

    if not md_text.startswith("---\n"):
        return {}, md_text
    end_idx = md_text.find("\n---\n", 4)
    if end_idx == -1:
        return {}, md_text
    fm_raw = md_text[4:end_idx]
    body = md_text[end_idx + 5 :]
    meta = yaml.safe_load(fm_raw) or {}
    return meta, body


def slugify_ascii(text: str, max_len: int = 48) -> str:
    """Build a deterministic ASCII/Korean-safe slug for HTML anchors."""
    if not text:
        return "section"
    s = strip_md_bold(text).lower()
    # Keep ASCII alphanumerics and Hangul; convert separators to hyphens
    s = re.sub(r"[^0-9a-z가-힣]+", "-", s).strip("-")
    if not s:
        return hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]
    if len(s) > max_len:
        suffix = hashlib.sha1(text.encode("utf-8")).hexdigest()[:6]
        s = s[: max_len - 7].rstrip("-") + "-" + suffix
    return s
