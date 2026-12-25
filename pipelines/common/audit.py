"""Dual integrity auditing, bidirectional source/issue linking, and global report builders.

Inherits the Colab Pipeline A v1.3 schema for:
- build_structured_sources_and_issues
- unverified_backlog.{json,md}
- edit_lookup_index.json
- sync_manifest.json
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

from .markdown_utils import (
    PIPELINE_VERSION,
    SHA256_BASIS,
    detect_doc_issue_status,
    detect_inline_flags,
    expand_issue_ids,
    expand_source_ids,
    is_source_unverified,
)


def build_structured_sources_and_issues(
    doc_id: str,
    track: str,
    sources_header: Optional[List[str]],
    source_entries: List[Dict[str, Any]],
    issue_entries: List[Dict[str, Any]],
    all_events: List[Dict[str, Any]],
    master_issues_map: Optional[Dict[str, Dict[str, Any]]],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Perform bidirectional source/issue/event cross-referencing and MASTER_CONTROL sync."""
    ev_by_source: Dict[str, List[str]] = defaultdict(list)
    for ev in all_events:
        for sid in ev.get("sources", []):
            ev_by_source[sid.upper()].append(ev["event_id"])

    structured_sources: List[Dict[str, Any]] = []
    source_status_map: Dict[str, Dict[str, Any]] = {}
    for entry in source_entries:
        row = entry["row"]
        origin = entry["origin"]
        rec: Dict[str, str] = {}
        if sources_header:
            for i, col in enumerate(sources_header):
                rec[col] = row[i] if i < len(row) else ""
        sid = (row[0] if row else "").strip().upper()
        read_status = ""
        for k, v in rec.items():
            if "열람" in k or "상태" in k:
                read_status = v.strip()
                break
        if not read_status and len(row) >= 7:
            read_status = row[6].strip()
        needs_rev = is_source_unverified(read_status)
        used_evs = ev_by_source.get(sid, [])
        source_status_map[sid] = {
            "read_status": read_status or "미기재",
            "needs_review": needs_rev,
            "origin": origin,
        }
        structured_sources.append(
            {
                "source_id": sid,
                "title": row[1].strip() if len(row) > 1 else "",
                "author": row[2].strip() if len(row) > 2 else "",
                "date": row[3].strip() if len(row) > 3 else "",
                "url_or_id": row[4].strip() if len(row) > 4 else "",
                "locator": row[5].strip() if len(row) > 5 else "",
                "read_status": read_status or "미기재",
                "needs_review": needs_rev,
                "used_by_events": used_evs,
                "origin": origin,
                "raw_columns": rec,
            }
        )

    doc_inline_flags: List[Dict[str, Any]] = []
    for ev in all_events:
        ev_unverified = False
        for sid in ev.get("sources", []):
            info = source_status_map.get(sid.upper())
            if info is None or info["needs_review"]:
                ev_unverified = True
                break
        ev["has_unverified_sources"] = ev_unverified

        combined_ev_text = " ".join(
            [
                ev.get("title", ""),
                ev.get("background", ""),
                ev.get("development", ""),
                ev.get("result", ""),
                ev.get("military_details", ""),
                " ".join(ev.get("extra_lines", [])),
            ]
        )
        flags = detect_inline_flags(combined_ev_text)
        ev["inline_flags"] = flags
        for fl in flags:
            doc_inline_flags.append(
                {
                    "doc_id": doc_id,
                    "event_id": ev["event_id"],
                    "anchor": ev["anchor"],
                    "origin": ev["origin"],
                    **fl,
                }
            )

    structured_issues: List[Dict[str, Any]] = []
    sync_mismatches: List[Dict[str, Any]] = []
    ev_issues_map: Dict[str, List[str]] = defaultdict(list)

    for entry in issue_entries:
        raw_line = entry["line"]
        origin = entry["origin"]
        ids = expand_issue_ids(raw_line)
        if not ids:
            continue
        doc_st = detect_doc_issue_status(raw_line)
        linked_srcs = expand_source_ids(raw_line)

        linked_evs: List[str] = []
        link_method = "none"
        if linked_srcs:
            ev_set: List[str] = []
            for sid in linked_srcs:
                for eid in ev_by_source.get(sid.upper(), []):
                    if eid not in ev_set:
                        ev_set.append(eid)
            if ev_set:
                linked_evs = ev_set
                link_method = "source_ref"

        if not linked_evs and all_events:
            mmdds = set(re.findall(r"\b(\d{2}-\d{2})\b", raw_line))
            same_part_evs = [e for e in all_events if e["origin"]["part_title"] == origin["part_title"]]
            cand_evs = same_part_evs if same_part_evs else all_events
            matched = []
            for ev in cand_evs:
                ev_mmdd = ev["start_date"][5:10] if len(ev.get("start_date", "")) >= 10 else ""
                if ev_mmdd and ev_mmdd in mmdds:
                    matched.append(ev["event_id"])
            if matched:
                linked_evs = matched
                link_method = "date_match"
            elif same_part_evs:
                linked_evs = [e["event_id"] for e in same_part_evs[:8]]
                link_method = "part_scope"

        for iid in ids:
            sheet_rec = master_issues_map.get(iid) if master_issues_map else None
            sheet_st = sheet_rec["status"] if sheet_rec else None
            sheet_src = sheet_rec["source_sheet"] if sheet_rec else None
            effective_st = sheet_st if sheet_st is not None else doc_st

            if sheet_st is not None and sheet_st != doc_st:
                sync_mismatches.append(
                    {
                        "issue_id": iid,
                        "doc_id": doc_id,
                        "doc_status": doc_st,
                        "master_sheet_status": sheet_st,
                        "master_sheet_source": sheet_src,
                        "origin": origin,
                    }
                )

            for eid in linked_evs:
                if iid not in ev_issues_map[eid]:
                    ev_issues_map[eid].append(iid)

            structured_issues.append(
                {
                    "issue_id": iid,
                    "doc_id": doc_id,
                    "track": track,
                    "status": effective_st,
                    "doc_status": doc_st,
                    "master_sheet_status": sheet_st,
                    "master_sheet_source": sheet_src,
                    "origin": origin,
                    "linked_sources": linked_srcs,
                    "linked_events": linked_evs,
                    "link_method": link_method,
                    "raw_text": raw_line,
                }
            )

    for ev in all_events:
        ev["linked_issues"] = ev_issues_map.get(ev["event_id"], [])

    return structured_sources, structured_issues, doc_inline_flags, sync_mismatches


def build_global_reports(
    all_full_jsons: List[Dict[str, Any]],
    manifest_entries: List[Dict[str, Any]],
    sync_meta: Dict[str, Any],
    master_issues_map: Optional[Dict[str, Dict[str, Any]]] = None,
) -> Tuple[Dict[str, Any], str, Dict[str, Any], Dict[str, Any]]:
    """Build unverified_backlog(.json/.md), sync_manifest.json, and edit_lookup_index.json."""
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    now_utc_hm = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    issues_queue: List[Dict[str, Any]] = []
    seen_issue_ids = set()
    sources_needing_review: List[Dict[str, Any]] = []
    inline_flags: List[Dict[str, Any]] = []
    sync_mismatches: List[Dict[str, Any]] = []
    status_dist: Dict[str, int] = defaultdict(int)
    issue_status_counts: Dict[str, int] = {"open": 0, "hold": 0, "resolved": 0}

    lookup_events: Dict[str, Any] = {}
    lookup_sources: Dict[str, Any] = {}
    lookup_issues: Dict[str, Any] = {}
    lookup_docs: Dict[str, Any] = {}

    for fj in all_full_jsons:
        meta = fj["meta"]
        doc_id = meta["doc_id"]
        ver = fj["verification"]
        lookup_docs[doc_id] = {
            "track": meta.get("track"),
            "github_path": meta.get("github_path", ""),
            "country_slug": meta.get("country_slug", meta.get("country", "")),
            "parts_merged": meta.get("parts_merged", 1),
            "sha256": meta.get("sha256", ""),
            "source_parts": meta.get("source_parts", []),
        }

        for per in fj.get("periods", []):
            for cat in per.get("categories", []):
                for ev in cat.get("events", []):
                    lookup_events[ev["event_id"]] = {
                        "doc_id": doc_id,
                        "date": ev["start_date"],
                        "title": ev["title"],
                        "anchor": ev["anchor"],
                        "origin": ev["origin"],
                        "linked_issues": ev["linked_issues"],
                        "has_unverified_sources": ev["has_unverified_sources"],
                    }

        for src in ver.get("sources", []):
            status_dist[src["read_status"]] += 1
            s_key = f"{doc_id}:{src['source_id']}"
            lookup_sources[s_key] = {
                "doc_id": doc_id,
                "source_id": src["source_id"],
                "title": src["title"],
                "read_status": src["read_status"],
                "needs_review": src["needs_review"],
                "used_by_events": src["used_by_events"],
                "origin": src["origin"],
            }
            if src["needs_review"]:
                sources_needing_review.append(
                    {
                        "doc_id": doc_id,
                        "source_id": src["source_id"],
                        "read_status": src["read_status"],
                        "title": src["title"],
                        "used_by_events": src["used_by_events"],
                        "origin": src["origin"],
                    }
                )

        for iss in ver.get("issues", []):
            iid = iss["issue_id"]
            st = iss["status"]
            if iid not in seen_issue_ids:
                seen_issue_ids.add(iid)
                issue_status_counts[st] = issue_status_counts.get(st, 0) + 1
                if st in ("open", "hold"):
                    issues_queue.append(iss)
            lookup_issues[iid] = {
                "doc_id": doc_id,
                "track": iss["track"],
                "status": st,
                "master_sheet_source": iss["master_sheet_source"],
                "origin": iss["origin"],
                "linked_sources": iss["linked_sources"],
                "linked_events": iss["linked_events"],
            }

        inline_flags.extend(ver.get("inline_flags", []))
        sync_mismatches.extend(ver.get("sync_mismatches", []))

    # Also include Track B issues from MASTER_CONTROL that were not parsed from doc footer text
    if master_issues_map:
        for iid, rec in sorted(master_issues_map.items()):
            if iid in seen_issue_ids:
                continue
            track_raw = rec.get("track", "")
            is_track_b = "B" in track_raw.upper() or iid.startswith("ISSUE-")
            if not is_track_b:
                continue
            st = rec["status"]
            seen_issue_ids.add(iid)
            issue_status_counts[st] = issue_status_counts.get(st, 0) + 1
            entry = {
                "issue_id": iid,
                "doc_id": rec.get("related_doc", ""),
                "track": "B",
                "status": st,
                "doc_status": None,
                "master_sheet_status": st,
                "master_sheet_source": rec.get("source_sheet"),
                "origin": {"part_title": rec.get("related_doc", ""), "drive_url": ""},
                "linked_sources": expand_source_ids(rec.get("detail", "")),
                "linked_events": [],
                "link_method": "master_sheet_only",
                "raw_text": f"[{iid}] {rec.get('topic', '')} — {rec.get('detail', '')}".strip(),
            }
            lookup_issues[iid] = {
                "doc_id": entry["doc_id"],
                "track": "B",
                "status": st,
                "master_sheet_source": entry["master_sheet_source"],
                "origin": entry["origin"],
                "linked_sources": entry["linked_sources"],
                "linked_events": [],
            }
            if st in ("open", "hold"):
                issues_queue.append(entry)

    issues_queue.sort(key=lambda x: x["issue_id"])

    backlog_json = {
        "generated_at": now_iso,
        "pipeline_version": PIPELINE_VERSION,
        "master_sheet_sync": sync_meta,
        "summary": {
            "docs_processed": len(all_full_jsons),
            "open_issues": issue_status_counts.get("open", 0),
            "hold_issues": issue_status_counts.get("hold", 0),
            "resolved_issues": issue_status_counts.get("resolved", 0),
            "sources_by_read_status": dict(status_dist),
            "inline_flags_count": len(inline_flags),
            "sync_mismatches_count": len(sync_mismatches),
        },
        "issues_queue": issues_queue,
        "sources_needing_review": sources_needing_review,
        "inline_flags": inline_flags,
        "sync_mismatches": sync_mismatches,
    }

    md_lines = [
        f"# WW2_Archive 통합 보충조사 대기 목록 ({now_utc_hm})",
        "",
        "## 요약",
        f"- 대상 문서 수: **{len(all_full_jsons)}건**",
        f"- 이슈 현황: 미해결 **{issue_status_counts.get('open', 0)}건** / 보류 **{issue_status_counts.get('hold', 0)}건** / 해결 **{issue_status_counts.get('resolved', 0)}건**",
        f"- 출처 열람 상태 분포: `{json.dumps(dict(status_dist), ensure_ascii=False)}`",
        f"- 본문 인라인 검토 플래그: **{len(inline_flags)}건**",
        f"- 문서 ↔ MASTER_CONTROL 상태 불일치: **{len(sync_mismatches)}건**",
        f"- 제어판 동기화 출처: 활성 `{sync_meta.get('active_sheet')}` + 아카이브 `{sync_meta.get('archive_sheets')}` (총 {sync_meta.get('total_unique_issues', 0):,}건)",
        "",
        "## 미해결·보류 이슈 큐",
        "| 이슈 ID | 문서 | 상태 | 동기화 시트 | 원본 수정 파트 | 연결 출처 | 티켓 | 요약 |",
        "| :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- |",
    ]
    for iss in issues_queue:
        part_t = iss["origin"].get("part_title", "")
        part_u = iss["origin"].get("drive_url", "")
        part_md = f"[{part_t}]({part_u})" if part_u else part_t
        srcs_s = ", ".join(iss["linked_sources"][:5]) + ("…" if len(iss["linked_sources"]) > 5 else "")
        raw_clean = re.sub(r"^[\-\*]\s*\[?(?:ISSUE|ISS)-\d+\]?\s*", "", iss["raw_text"]).replace("|", "\\|")
        summary_s = raw_clean[:90] + ("…" if len(raw_clean) > 90 else "")
        sheet_lbl = (
            "활성"
            if iss["master_sheet_source"] == "WW2_Archive_MASTER_CONTROL"
            else ("아카이브" if iss["master_sheet_source"] else "문서단독")
        )
        track_folder = "track_b" if iss["track"] == "B" else "track_a"
        ticket_link = f"[{iss['issue_id']}.md](pending/{track_folder}/{iss['issue_id']}.md)"
        md_lines.append(
            f"| {iss['issue_id']} | {iss['doc_id']} | {iss['status']} | {sheet_lbl} | {part_md} | {srcs_s} | {ticket_link} | {summary_s} |"
        )

    manifest_json = {
        "generated_at": now_iso,
        "pipeline_version": PIPELINE_VERSION,
        "sha256_basis": SHA256_BASIS,
        "master_sheet_sync": sync_meta,
        "files": manifest_entries,
    }

    lookup_json = {
        "generated_at": now_iso,
        "pipeline_version": PIPELINE_VERSION,
        "docs": lookup_docs,
        "events": lookup_events,
        "sources": lookup_sources,
        "issues": lookup_issues,
    }

    return backlog_json, "\n".join(md_lines) + "\n", manifest_json, lookup_json
