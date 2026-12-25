"""Stage B4: Entity photo manifest (Wikimedia Commons) and Track B pending issue tickets.

Responsibilities:
1. Build media/entity_photos.yaml for categories 01~09 and 16~19:
   - Default mode: generates deterministic search_keywords + archive_photo_ids manifest.
   - --fetch-photos: enriches non-verified entries via Wikimedia Commons API.
   - ABSOLUTE INVARIANT: never overwrites or deletes entries with `status: verified`.
2. Separate open/hold Track B issues (ISSUE-xxx) from combined active + archive Excel into
   individual tickets under issues/pending/track_b/{ISSUE-ID}.{md,json} (with Google Deep Research
   prompt template targeting content/supplements/track_b/{ISSUE-ID}_verified.md).
3. Generate issues/unverified_backlog.{json,md}, issues/discrepancies.md,
   state/sync_manifest.json, and reports/edit_lookup_index.json.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from pipelines.common.audit import build_global_reports
from pipelines.common.markdown_utils import format_yaml_frontmatter
from pipelines.common.paths import COUNTRY_CODE_TO_SLUG, REPO_ROOT, ensure_workspace_dirs
from pipelines.common.wikimedia import (
    fetch_photos_for_manifest,
    load_verified_media_yaml,
    write_media_yaml,
)

PHOTO_ELIGIBLE_CATEGORIES = {f"{i:02d}" for i in range(1, 10)} | {"16", "17", "18", "19"}

COUNTRY_EN_NAMES = {
    "germany": "Germany World War II",
    "france": "France World War II",
    "united-kingdom": "British World War II",
    "united-states": "United States World War II",
    "japan": "Japan World War II",
    "italy": "Italy World War II",
    "soviet-union": "Soviet Union World War II",
}


def _build_search_keywords(ent: Dict[str, Any]) -> List[str]:
    kws: List[str] = []
    c_en = COUNTRY_EN_NAMES.get(ent.get("country_slug", ""), "World War II")
    native = (ent.get("native_name") or "").strip()
    name = (ent.get("name") or "").strip()
    for arch_id in ent.get("archive_photo_ids") or []:
        if arch_id and arch_id not in kws:
            kws.append(arch_id)
    if native:
        # Clean parentheses/extra notes for better Wikimedia search precision
        clean_nat = re.sub(r"\s*\([^\)]*\)", "", native).split("/")[0].strip()
        if clean_nat:
            kws.append(f"{clean_nat} WWII")
            if clean_nat != name:
                kws.append(f"{clean_nat} {c_en}")
    elif name:
        clean_n = re.sub(r"\s*\([^\)]*\)", "", name).split("/")[0].strip()
        if clean_n:
            kws.append(f"{clean_n} {c_en}")
    # Deduplicate preserving order
    out: List[str] = []
    for k in kws:
        if k and k not in out:
            out.append(k)
    return out[:4]


def _resolve_related_github_path(related_doc: str, doc_lookup: Dict[str, Dict[str, Any]]) -> str:
    if not related_doc:
        return ""
    base = re.sub(r"_part\d+$", "", related_doc.strip(), flags=re.IGNORECASE)
    if base in doc_lookup:
        return doc_lookup[base].get("github_path", "")
    m = re.match(r"^([A-Z]{2})_(\d{2}-[a-z0-9\-]+)", base, re.IGNORECASE)
    if m:
        c_slug = COUNTRY_CODE_TO_SLUG.get(m.group(1).upper(), "")
        if c_slug:
            return f"{c_slug}/{m.group(2).lower()}.md"
    return ""


def _render_issue_ticket_md(ticket: Dict[str, Any]) -> str:
    fm = format_yaml_frontmatter(
        {
            "issue_id": ticket["issue_id"],
            "track": "B",
            "status": ticket["status"],
            "raw_status": ticket["raw_status"],
            "issue_type": ticket["issue_type"],
            "registered_date": ticket["registered_date"],
            "related_doc": ticket["related_doc"],
            "github_path": ticket["github_path"],
            "canonical_md_path": f"content/track_b_countries/{ticket['github_path']}" if ticket["github_path"] else "",
            "supplement_target_path": f"content/supplements/track_b/{ticket['issue_id']}_verified.md",
            "source_sheet": ticket["source_sheet"],
        }
    )
    canonical_ref = (
        f"`content/track_b_countries/{ticket['github_path']}`" if ticket["github_path"] else f"`{ticket['related_doc']}`"
    )
    return f"""{fm}

# [{ticket['issue_id']}] {ticket['topic'] or ticket['related_doc']}

## 1. 기본 정보
- **이슈 ID:** `{ticket['issue_id']}`
- **상태:** `{ticket['status']}` ({ticket['raw_status'] or '미기재'})
- **유형:** {ticket['issue_type'] or '미분류'}
- **등록일:** {ticket['registered_date'] or '미기재'}
- **원본 문서 경로:** {canonical_ref}
- **관련 문서/파트:** `{ticket['related_doc']}`
- **동기화 출처 시트:** `{ticket['source_sheet']}`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
{ticket['detail'] or '(상세 내용 미기재)'}

## 3. 원인 분석 및 권장 검증 방법
{ticket['method'] or '(검증 방법 미기재)'}

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — {ticket['issue_id']}]
1. 대상 정본 문서: {ticket['related_doc']} ({ticket['github_path'] or 'Track B'})
2. 검증 주제: {ticket['topic'] or '(주제 참조)'}
3. 미해결/불일치 쟁점:
{ticket['detail']}
4. 권장 검증 방법 및 1차 사료:
{ticket['method']}

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/{ticket['issue_id']}_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "{ticket['issue_id']}"
  target_doc: "{re.sub(r'_part\\d+$', '', ticket['related_doc'], flags=re.IGNORECASE)}"
  github_path: "{ticket['github_path']}"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
"""


def run_stage4_media_and_issues(
    full_jsons: List[Dict[str, Any]],
    entities_index: Dict[str, Any],
    manifest_entries: List[Dict[str, Any]],
    master_issues_map: Dict[str, Dict[str, Any]],
    sync_meta: Dict[str, Any],
    repo_root: str | Path = REPO_ROOT,
    fetch_photos: bool = False,
    fetch_delay: float = 0.6,
    max_fetch: int = 0,
) -> Dict[str, Any]:
    """Run Stage B4: entity_photos.yaml + Track B issue tickets + global backlogs."""
    root = Path(repo_root)
    ensure_workspace_dirs(root)

    # 1. Build media/entity_photos.yaml (preserving verified lock!)
    entity_yaml_path = root / "media" / "entity_photos.yaml"
    verified_existing = load_verified_media_yaml(entity_yaml_path)

    photo_entries: Dict[str, Dict[str, Any]] = {}
    for ent in entities_index.get("entities", []):
        if str(ent.get("category_no", "")).zfill(2) not in PHOTO_ELIGIBLE_CATEGORIES:
            continue
        eid = ent["entity_id"]
        if eid in verified_existing:
            photo_entries[eid] = verified_existing[eid]
            continue
        photo_entries[eid] = {
            "entity_id": eid,
            "entity_type": ent["entity_type"],
            "doc_id": ent["doc_id"],
            "country_slug": ent["country_slug"],
            "category_no": ent["category_no"],
            "github_path": ent["github_path"],
            "anchor_id": ent.get("anchor_id", ""),
            "name": ent.get("name", ""),
            "native_name": ent.get("native_name", ""),
            "status": "pending_fetch",
            "archive_photo_ids": ent.get("archive_photo_ids") or [],
            "search_keywords": _build_search_keywords(ent),
            "image_url": None,
            "source_page_url": None,
            "wikimedia_archive_id": None,
            "credit": None,
            "license": None,
        }

    fetch_stats = {"auto_fetched": 0, "kept_verified": len(verified_existing), "pending_fetch": len(photo_entries), "errors": 0}
    if fetch_photos:
        fetch_stats = fetch_photos_for_manifest(
            photo_entries,
            verified_keys=set(verified_existing.keys()),
            delay=fetch_delay,
            max_fetch=max_fetch,
        )

    preserved_verified_count = write_media_yaml(
        photo_entries,
        entity_yaml_path,
        header_comment="media/entity_photos.yaml — Track B 엔티티(01~09, 16~19) 아카이브 사진 매니페스트",
    )

    # Ensure media/timeline_photos.yaml exists (preserving any verified entries)
    timeline_yaml_path = root / "media" / "timeline_photos.yaml"
    if not timeline_yaml_path.exists():
        write_media_yaml(
            {},
            timeline_yaml_path,
            header_comment="media/timeline_photos.yaml — Track A 타임라인 스텝 사진 매니페스트 (2단계 대비)",
        )

    # 2. Separate Track B pending issue tickets (issues/pending/track_b/{ISSUE-ID}.{md,json})
    doc_lookup = {fj["meta"]["doc_id"]: fj["meta"] for fj in full_jsons}
    pending_dir = root / "issues" / "pending" / "track_b"
    resolved_dir = root / "issues" / "resolved" / "track_b"
    pending_dir.mkdir(parents=True, exist_ok=True)
    resolved_dir.mkdir(parents=True, exist_ok=True)

    resolved_ticket_ids = {p.stem for p in resolved_dir.glob("*.md")}
    tickets_created: List[Dict[str, Any]] = []

    # Collect Track B issues from master_issues_map (authoritative) + doc-only issues
    combined_tb_issues: Dict[str, Dict[str, Any]] = {}
    for iid, rec in sorted(master_issues_map.items()):
        is_tb = "B" in str(rec.get("track", "")).upper() or iid.startswith("ISSUE-")
        if not is_tb:
            continue
        combined_tb_issues[iid] = dict(rec)

    for fj in full_jsons:
        doc_id = fj["meta"]["doc_id"]
        for iss in fj["verification"].get("issues", []):
            iid = iss["issue_id"]
            if iid not in combined_tb_issues:
                combined_tb_issues[iid] = {
                    "issue_id": iid,
                    "registered_date": fj["meta"].get("last_modified", ""),
                    "issue_type": "문서검증필요",
                    "track": "조사 B",
                    "related_doc": iss["origin"].get("part_title", doc_id),
                    "topic": f"{doc_id} 검증 항목",
                    "detail": iss["raw_text"],
                    "method": "1차 사료 및 공식 아카이브 원문 대조 필요",
                    "raw_status": iss["status"],
                    "status": iss["status"],
                    "resolved_date": "",
                    "source_sheet": "document_only",
                }

    active_pending_ids = set()
    for iid, rec in sorted(combined_tb_issues.items()):
        if rec.get("status") not in ("open", "hold"):
            continue
        if iid in resolved_ticket_ids:
            continue
        active_pending_ids.add(iid)
        gh_path = _resolve_related_github_path(rec.get("related_doc", ""), doc_lookup)
        ticket = {
            **rec,
            "github_path": gh_path,
            "canonical_md_path": f"content/track_b_countries/{gh_path}" if gh_path else "",
            "supplement_target_path": f"content/supplements/track_b/{iid}_verified.md",
        }
        (pending_dir / f"{iid}.md").write_text(_render_issue_ticket_md(ticket), encoding="utf-8")
        (pending_dir / f"{iid}.json").write_text(
            json.dumps(ticket, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        tickets_created.append(ticket)

    # Remove stale tickets from pending_dir that are now resolved
    for old_f in list(pending_dir.glob("ISSUE-*.md")) + list(pending_dir.glob("ISSUE-*.json")):
        if old_f.stem not in active_pending_ids:
            old_f.unlink()

    # 3. Build global backlog, edit_lookup_index, sync_manifest, and discrepancies.md
    backlog_json, backlog_md, manifest_json, lookup_json = build_global_reports(
        full_jsons, manifest_entries, sync_meta, master_issues_map=master_issues_map
    )
    (root / "issues" / "unverified_backlog.json").write_text(
        json.dumps(backlog_json, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (root / "issues" / "unverified_backlog.md").write_text(backlog_md, encoding="utf-8")
    (root / "state" / "sync_manifest.json").write_text(
        json.dumps(manifest_json, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (root / "reports" / "edit_lookup_index.json").write_text(
        json.dumps(lookup_json, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Build consolidated issues/discrepancies.md across all Track B docs
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    disc_lines = [
        f"# WW2_Archive 수치·사료 불일치 통합 기록 ({now_iso})",
        "",
        "| 문서 ID | 국가 | 항목 | 출처별 수치/해석 | 원인 분석 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    disc_total = 0
    for fj in full_jsons:
        meta = fj["meta"]
        for drow in fj["verification"].get("discrepancies", []):
            vals = list(drow.values())
            c0 = (vals[0] if len(vals) > 0 else "").replace("|", "\\|").replace("\n", " ")[:80]
            c1 = (vals[1] if len(vals) > 1 else "").replace("|", "\\|").replace("\n", " ")[:120]
            c2 = (vals[2] if len(vals) > 2 else "").replace("|", "\\|").replace("\n", " ")[:120]
            disc_lines.append(f"| {meta['doc_id']} | {meta['country_slug']} | {c0} | {c1} | {c2} |")
            disc_total += 1
    (root / "issues" / "discrepancies.md").write_text("\n".join(disc_lines) + "\n", encoding="utf-8")

    return {
        "entity_photos_count": len(photo_entries),
        "verified_photos_preserved": preserved_verified_count,
        "fetch_stats": fetch_stats,
        "pending_tickets_count": len(tickets_created),
        "discrepancies_total": disc_total,
        "backlog_summary": backlog_json["summary"],
    }
