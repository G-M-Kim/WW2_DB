"""Stage B5: Build wiki_search_index.json, supplement overlay, state snapshots, and Track B audit report.

Combines:
- content/track_b_countries/{country}/{NN-slug}.md
- content/supplements/track_b/*_verified.md (non-destructive override layer)
- data/track_b/place_aliases.json
- data/track_b/entities_index.json
- media/entity_photos.yaml
into dist_data/wiki_search_index.json, dist_data/backlinks.json, and reports/audit_report_track_b.{json,md}.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import yaml

from pipelines.common.control_loader import load_cursor_control, load_research_log_combined
from pipelines.common.markdown_utils import PIPELINE_VERSION, SHA256_BASIS, strip_md_bold
from pipelines.common.paths import COUNTRY_NAMES_KO, REPO_ROOT, ensure_workspace_dirs
from pipelines.common.supplements import find_supplements_for_doc, load_supplements

TRACK_B_REF_RE = re.compile(r"\[참조:\s*([A-Z]{2})_(\d{2}-[a-z0-9\-]+)\]", re.IGNORECASE)


def _write_state_snapshots(control_dir: Path, root: Path) -> None:
    """Save Cursor_Control YAML snapshot and recent Research_Log Markdown snapshot."""
    cursor = load_cursor_control(control_dir)
    if cursor:
        (root / "state" / "cursor_snapshot.yaml").write_text(
            yaml.safe_dump(cursor, allow_unicode=True, sort_keys=False),
            encoding="utf-8",
        )
    log_rows, log_header = load_research_log_combined(control_dir, limit_recent=60)
    lines = [
        "# WW2_Archive Research Log Snapshot (최근 60건)",
        "",
    ]
    if log_header and log_rows:
        lines.append("| " + " | ".join(log_header) + " |")
        lines.append("| " + " | ".join([":---"] * len(log_header)) + " |")
        for r in log_rows:
            padded = r + [""] * (len(log_header) - len(r))
            safe = [c.replace("|", "\\|").replace("\n", " ")[:120] for c in padded[: len(log_header)]]
            lines.append("| " + " | ".join(safe) + " |")
    else:
        lines.append("> Research_Log 데이터가 아직 동기화되지 않았습니다.")
    (root / "state" / "research_log_snapshot.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def _extract_plain_excerpt(body_md: str, max_chars: int = 360) -> str:
    cleaned = re.sub(r'<a id="[^"]+"></a>', "", body_md or "")
    cleaned = re.sub(r"^#{1,6}\s+.*$", "", cleaned, flags=re.MULTILINE)
    cleaned = re.sub(r"^\|.*\|$", "", cleaned, flags=re.MULTILINE)
    cleaned = re.sub(r"\s+", " ", strip_md_bold(cleaned)).strip()
    return cleaned[:max_chars] + ("…" if len(cleaned) > max_chars else "")


def run_stage5_build_and_audit(
    full_jsons: List[Dict[str, Any]],
    entities_index: Dict[str, Any],
    place_aliases: Dict[str, Any],
    audit_results: List[Dict[str, Any]],
    stage4_stats: Dict[str, Any],
    sync_meta: Dict[str, Any],
    control_dir: str | Path,
    repo_root: str | Path = REPO_ROOT,
) -> Dict[str, Any]:
    """Generate dist_data/wiki_search_index.json, backlinks.json, state snapshots, and audit reports."""
    root = Path(repo_root)
    ensure_workspace_dirs(root)
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # 1. Load supplements override layer (content/supplements/track_b/)
    supplements_map = load_supplements(root / "content" / "supplements" / "track_b")

    # 2. Load entity_photos.yaml
    photos_path = root / "media" / "entity_photos.yaml"
    entity_photos: Dict[str, Any] = {}
    if photos_path.exists():
        loaded = yaml.safe_load(photos_path.read_text(encoding="utf-8"))
        if isinstance(loaded, dict):
            entity_photos = loaded

    # Map aliases by doc_id and global lookup for synonym-enriched document search
    aliases_by_country: Dict[str, List[str]] = defaultdict(list)
    for entry in place_aliases.get("entries", []):
        c_slug = entry["country_slug"]
        for al in entry.get("aliases", []):
            if al not in aliases_by_country[c_slug]:
                aliases_by_country[c_slug].append(al)

    # 3. Build dist_data/wiki_search_index.json + Track B cross-reference backlinks
    wiki_docs: List[Dict[str, Any]] = []
    b_to_b: Dict[str, List[str]] = {}
    supplements_applied_total = 0

    for fj in full_jsons:
        meta = fj["meta"]
        doc_id = meta["doc_id"]
        gh_path = meta["github_path"]
        body_md = fj.get("body_markdown", "")
        supps = find_supplements_for_doc(supplements_map, doc_id, gh_path)
        supplements_applied_total += len(supps)

        # Collect cross-references [참조: CC_NN-slug]
        refs = sorted(
            set(
                f"{m.group(1).upper()}_{m.group(2).lower()}"
                for m in TRACK_B_REF_RE.finditer(body_md)
                if f"{m.group(1).upper()}_{m.group(2).lower()}" != doc_id
            )
        )
        if refs:
            b_to_b[gh_path] = refs

        # Collect searchable keywords (headings + entity names + supplement texts + aliases if cat 13)
        headings = [a["heading"] for a in fj.get("anchors", [])]
        structured = fj.get("structured", {})
        item_names = []
        for it in structured.get("items", [])[:120]:
            nm = it.get("display_name") or it.get("name") or it.get("title") or ""
            nat = it.get("native_name") or ""
            if nm:
                item_names.append(nm)
            if nat and nat != nm:
                item_names.append(nat)

        supp_text = " ".join(s.get("body_markdown", "")[:300] for s in supps)

        wiki_docs.append(
            {
                "doc_id": doc_id,
                "seq": meta["seq"],
                "country_code": meta["country_code"],
                "country_slug": meta["country_slug"],
                "country_name": COUNTRY_NAMES_KO.get(meta["country_slug"], meta["country_slug"]),
                "category_no": meta["category_no"],
                "category_name": meta.get("category_name", ""),
                "github_path": gh_path,
                "title": fj.get("title", doc_id),
                "parts_merged": meta["parts_merged"],
                "last_modified": meta.get("last_modified", ""),
                "sha256": meta.get("sha256", ""),
                "source_count": meta.get("source_count", 0),
                "open_issue_count": meta.get("open_issue_count", 0),
                "headings": headings[:40],
                "keywords": item_names[:160],
                "excerpt": _extract_plain_excerpt(body_md),
                "cross_refs": refs,
                "supplements": [
                    {
                        "issue_id": s["issue_id"],
                        "title": s["title"],
                        "verified_at": s["verified_at"],
                        "supplement_file": s["supplement_file"],
                        "body_markdown": s["body_markdown"],
                    }
                    for s in supps
                ],
                "supplement_excerpt": supp_text[:400],
            }
        )

    # Enrich entities for client-side instant search with photo info & place alias tags
    wiki_entities: List[Dict[str, Any]] = []
    for ent in entities_index.get("entities", []):
        eid = ent["entity_id"]
        photo = entity_photos.get(eid) or {}
        wiki_entities.append(
            {
                "entity_id": eid,
                "entity_type": ent["entity_type"],
                "doc_id": ent["doc_id"],
                "country_slug": ent["country_slug"],
                "country_name": ent["country_name"],
                "category_no": ent["category_no"],
                "github_path": ent["github_path"],
                "anchor_id": ent.get("anchor_id", ""),
                "name": ent.get("name", ""),
                "native_name": ent.get("native_name", ""),
                "deployment_status": ent.get("deployment_status"),
                "scale_score": ent.get("scale_score"),
                "needs_human_review": ent.get("needs_human_review"),
                "photo_status": photo.get("status"),
                "image_url": photo.get("image_url"),
                "archive_photo_ids": ent.get("archive_photo_ids") or [],
            }
        )

    wiki_index = {
        "generated_at": now_iso,
        "pipeline_version": PIPELINE_VERSION,
        "stats": {
            "total_docs": len(wiki_docs),
            "total_entities": len(wiki_entities),
            "total_place_aliases": place_aliases.get("total_entries", 0),
            "supplements_applied": supplements_applied_total,
            "verified_photos": stage4_stats.get("verified_photos_preserved", 0),
            "pending_track_b_tickets": stage4_stats.get("pending_tickets_count", 0),
        },
        "documents": wiki_docs,
        "entities": wiki_entities,
        "place_aliases": place_aliases.get("entries", []),
        "industrial_comparisons": entities_index.get("industrial_comparisons", {}),
    }
    (root / "dist_data" / "wiki_search_index.json").write_text(
        json.dumps(wiki_index, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Update or create dist_data/backlinks.json preserving existing Track A links if present
    bl_path = root / "dist_data" / "backlinks.json"
    existing_bl: Dict[str, Any] = {}
    if bl_path.exists():
        try:
            existing_bl = json.loads(bl_path.read_text(encoding="utf-8"))
        except Exception:
            existing_bl = {}
    backlinks_payload = {
        "generated_at": now_iso,
        "pipeline_version": PIPELINE_VERSION,
        "a_to_b": existing_bl.get("a_to_b", {}),
        "b_to_a": existing_bl.get("b_to_a", {}),
        "b_to_b": b_to_b,
        "stats": {
            "track_a_events_with_b_refs": len(existing_bl.get("a_to_b", {})),
            "track_b_docs_referenced_by_a": len(existing_bl.get("b_to_a", {})),
            "track_b_docs_with_cross_refs": len(b_to_b),
        },
    }
    bl_path.write_text(json.dumps(backlinks_payload, ensure_ascii=False, indent=2), encoding="utf-8")

    # Initialize dist_data/timeline_steps.json if absent
    ts_path = root / "dist_data" / "timeline_steps.json"
    if not ts_path.exists():
        ts_path.write_text(
            json.dumps(
                {
                    "generated_at": now_iso,
                    "pipeline_version": PIPELINE_VERSION,
                    "steps": [],
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    # 4. Write state snapshots
    _write_state_snapshots(Path(control_dir), root)

    # 5. Write reports/audit_report_track_b.{json,md}
    pass_cnt = sum(1 for r in audit_results if r["status"] == "PASS")
    fail_cnt = len(audit_results) - pass_cnt
    total_parts = sum(r["parts_count"] for r in audit_results)
    total_sources = sum(r["sources_count"] for r in audit_results)
    total_disc = sum(r["discrepancies_count"] for r in audit_results)
    total_tbl_mm = sum(r["table_column_mismatches"] for r in audit_results)
    total_orphans = sum(r["orphan_lines_count"] for r in audit_results)
    min_split_ret = min((r["split_retention_pct"] for r in audit_results), default=100.0)
    min_body_ret = min((r["body_retention_pct"] for r in audit_results), default=100.0)
    min_docx_ret = min((r["docx_retention_pct"] for r in audit_results), default=100.0)

    audit_report_json = {
        "generated_at": now_iso,
        "pipeline_version": PIPELINE_VERSION,
        "sha256_basis": SHA256_BASIS,
        "all_pass": (fail_cnt == 0 and len(audit_results) > 0),
        "master_sheet_sync": sync_meta,
        "summary": {
            "total_docs": len(audit_results),
            "pass_docs": pass_cnt,
            "fail_docs": fail_cnt,
            "total_parts_merged": total_parts,
            "total_sources": total_sources,
            "total_discrepancies": total_disc,
            "min_docx_retention_pct": min_docx_ret,
            "min_split_retention_pct": min_split_ret,
            "min_body_retention_pct": min_body_ret,
            "total_table_column_mismatches": total_tbl_mm,
            "total_orphan_lines": total_orphans,
            "total_entities": entities_index.get("total_entities", 0),
            "entities_by_type": entities_index.get("by_type", {}),
            "total_place_aliases": place_aliases.get("total_entries", 0),
            "entity_photos_manifest": stage4_stats.get("entity_photos_count", 0),
            "pending_track_b_tickets": stage4_stats.get("pending_tickets_count", 0),
            "supplements_applied": supplements_applied_total,
        },
        "results": audit_results,
    }
    (root / "reports" / "audit_report_track_b.json").write_text(
        json.dumps(audit_report_json, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    md_lines = [
        f"# WW2_Archive 조사 B 무결성 감사 리포트 ({now_iso})",
        "",
        "## 종합 요약",
        f"- **전체 판정:** `{'PASS' if audit_report_json['all_pass'] else 'FAIL'}` (처리 문서 **{len(audit_results)}건** / PASS **{pass_cnt}건** / FAIL **{fail_cnt}건**)",
        f"- **병합 파트 수:** **{total_parts}개** `.docx` 파트",
        f"- **최저 보존율:** DOCX→MD **{min_docx_ret}%** · 구역 분리 **{min_split_ret}%** · 본문 병합 **{min_body_ret}%**",
        f"- **표 열 수 불일치:** **{total_tbl_mm}건** | **고아 줄(orphan_lines):** **{total_orphans}건**",
        f"- **추출 구조화 데이터:** 엔티티 **{entities_index.get('total_entities', 0):,}건** (`{json.dumps(entities_index.get('by_type', {}), ensure_ascii=False)}`) · 당시↔현대 지명 동의어 **{place_aliases.get('total_entries', 0):,}건**",
        f"- **미디어 및 보완조사:** 사진 매니페스트 **{stage4_stats.get('entity_photos_count', 0):,}건** (확정 보존 {stage4_stats.get('verified_photos_preserved', 0)}건) · 조사 B 미해결/보류 티켓 **{stage4_stats.get('pending_tickets_count', 0):,}건** · 보완 오버라이드 적용 **{supplements_applied_total}건**",
        f"- **MASTER_CONTROL 동기화:** 활성 `{sync_meta.get('active_sheet')}` + 아카이브 {len(sync_meta.get('archive_sheets', []))}종 = 총 **{sync_meta.get('total_unique_issues', 0):,}건**",
        "",
        "## 문서별 상세 감사표",
        "| 순번 | 문서 ID | 국가 | 파트 | 출처 | 불일치 | 이슈 | DOCX→MD | 분리 보존율 | 본문 보존율 | 표 불일치 | 상태 |",
        "| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in audit_results:
        md_lines.append(
            f"| {r['seq']} | {r['doc_id']} | {r['country_slug']} | {r['parts_count']} | "
            f"{r['sources_count']} | {r['discrepancies_count']} | {r['issues_count']} | "
            f"{r['docx_retention_pct']}% | {r['split_retention_pct']}% | {r['body_retention_pct']}% | "
            f"{r['table_column_mismatches']} | **{r['status']}** |"
        )
    (root / "reports" / "audit_report_track_b.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    return {
        "audit_report": audit_report_json,
        "wiki_stats": wiki_index["stats"],
        "backlinks_stats": backlinks_payload["stats"],
    }
