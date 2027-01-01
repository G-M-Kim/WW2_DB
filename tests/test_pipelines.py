"""Comprehensive unit & integration test suite for WW2_Archive pipelines (Track B + Stage 2 Track A)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import List, Tuple

import docx
import openpyxl
import pytest
import yaml
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

from pipelines.common.control_loader import load_master_control_issues_combined
from pipelines.common.docx_converter import convert_docx_to_markdown
from pipelines.common.markdown_utils import (
    check_table_column_consistency,
    expand_issue_ids,
    expand_source_ids,
    sha256_short,
)
from pipelines.common.paths import REPO_ROOT, ensure_workspace_dirs
from pipelines.common.wikimedia import load_verified_media_yaml, write_media_yaml
from pipelines.run_pipeline import main as run_cli_main
from pipelines.track_b.stage1_preflight_zip import PreflightError, run_stage1_preflight
from pipelines.track_b.stage2_merge_track_b import run_stage2_merge
from pipelines.track_b.stage3_extract_entities import (
    ScaleScoreValidationError,
    parse_and_validate_scale_score,
    run_stage3_extract,
)
from pipelines.track_b.stage4_media_and_issues import run_stage4_media_and_issues
from pipelines.track_b.stage5_build_and_audit import run_stage5_build_and_audit
from pipelines.validate_ci import (
    check_audit_reports,
    check_index_path_consistency,
    check_scale_scores,
)
from web.wiki.build_wiki import build_and_verify_wiki


# ---------------------------------------------------------------------------
# Helpers to synthesize realistic Google-Docs-exported .docx & .xlsx fixtures
# ---------------------------------------------------------------------------

def _create_docx(
    path: Path,
    title: str,
    meta_rows: List[Tuple[str, str]],
    body_blocks: List[Tuple[str, object]],
    sources_rows: List[List[str]],
    disc_rows: List[List[str]],
    issue_lines: List[str],
    inject_sdt_in_first_table: bool = False,
) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    d = docx.Document()
    d.add_heading(title, level=0)
    d.add_heading("메타데이터 블록", level=1)

    t_meta = d.add_table(rows=1 + len(meta_rows), cols=2)
    t_meta.rows[0].cells[0].text = "메타데이터 항목"
    t_meta.rows[0].cells[1].text = "세부 기재 내용"
    for idx, (k, v) in enumerate(meta_rows, start=1):
        t_meta.rows[idx].cells[0].text = k
        t_meta.rows[idx].cells[1].text = v

    sdt_injected = False
    for kind, payload in body_blocks:
        if kind == "h1":
            d.add_heading(str(payload), level=1)
        elif kind == "h2":
            d.add_heading(str(payload), level=2)
        elif kind == "p":
            d.add_paragraph(str(payload))
        elif kind == "table":
            header, rows = payload  # type: ignore[misc]
            tbl = d.add_table(rows=1 + len(rows), cols=len(header))
            for ci, h in enumerate(header):
                tbl.rows[0].cells[ci].text = h
            for ri, rvals in enumerate(rows, start=1):
                for ci, val in enumerate(rvals):
                    if inject_sdt_in_first_table and not sdt_injected and ri == 1 and ci == 1:
                        # Simulate Google Docs dropdown smart chip (<w:sdt><w:sdtContent>)
                        import html as _html

                        esc_val = _html.escape(val, quote=True)
                        p_el = tbl.rows[ri].cells[ci].paragraphs[0]._p
                        sdt_xml = (
                            f'<w:sdt {nsdecls("w")}>'
                            f'<w:sdtPr><w:dropDownList w:lastValue="{esc_val}">'
                            f'<w:listItem w:displayText="IGNORED_OPTION" w:value="IGNORED_OPTION"/>'
                            f"</w:dropDownList></w:sdtPr>"
                            f"<w:sdtContent><w:r><w:t>{esc_val}</w:t></w:r></w:sdtContent>"
                            f"</w:sdt>"
                        )
                        p_el.append(parse_xml(sdt_xml))
                        sdt_injected = True
                    else:
                        tbl.rows[ri].cells[ci].text = val

    d.add_heading("7. 출처 및 사료 검증", level=1)
    if sources_rows:
        t_src = d.add_table(rows=1 + len(sources_rows), cols=7)
        for ci, h in enumerate(["ID", "문서명 / 저작물", "작성 주체", "작성일", "URL 또는 식별자", "페이지·표·문서번호", "열람 상태"]):
            t_src.rows[0].cells[ci].text = h
        for ri, rvals in enumerate(sources_rows, start=1):
            for ci, val in enumerate(rvals):
                t_src.rows[ri].cells[ci].text = val

    d.add_heading("8. 수치·사료 불일치 분석", level=1)
    if disc_rows:
        t_disc = d.add_table(rows=1 + len(disc_rows), cols=3)
        for ci, h in enumerate(["항목", "출처별 수치", "차이 원인 분석"]):
            t_disc.rows[0].cells[ci].text = h
        for ri, rvals in enumerate(disc_rows, start=1):
            for ci, val in enumerate(rvals):
                t_disc.rows[ri].cells[ci].text = val

    d.add_heading("9. 미해결 과제 및 검증 필요 항목", level=1)
    for il in issue_lines:
        d.add_paragraph(il)

    d.save(str(path))
    return path


def _create_control_workbooks(
    control_dir: Path,
    index_rows: List[List[object]],
    archive_issues: List[List[object]],
    active_issues: List[List[object]],
) -> None:
    control_dir.mkdir(parents=True, exist_ok=True)
    idx_header = [
        "순번", "국가코드", "국가명", "카테고리번호", "카테고리명",
        "Drive문서명", "GitHub상대경로", "상태", "하위진행단계",
        "Drive문서링크", "분량(자)", "최종수정일", "비고",
    ]
    iss_header = [
        "이슈ID", "등록일", "유형", "관련트랙", "관련문서",
        "항목/주제", "상세내용 및 출처별 수치", "원인분석 / 검증방법", "상태", "해결일",
    ]

    # Archive workbook
    wb_arch = openpyxl.Workbook()
    ws_i = wb_arch.active
    ws_i.title = "Issues_and_Discrepancies"
    ws_i.append(iss_header)
    for r in archive_issues:
        ws_i.append(r)
    wb_arch.save(str(control_dir / "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22.xlsx"))

    # Active workbook
    wb_act = openpyxl.Workbook()
    ws_c = wb_act.active
    ws_c.title = "Cursor_Control"
    ws_c.append(["항목", "현재 값", "설명 / 규칙"])
    ws_c.append(["[조사 B] 현재 상태", "completed", "테스트 픽스처"])

    ws_b = wb_act.create_sheet("Track_B_Index")
    ws_b.append(idx_header)
    for r in index_rows:
        ws_b.append(r)

    ws_l = wb_act.create_sheet("Research_Log")
    ws_l.append(["로그ID", "작업일시", "조사모드", "대상문서"])
    ws_l.append(["LOG-001", "2026-12-25", "조사 B", "DE_01-tanks"])

    ws_ai = wb_act.create_sheet("Issues_and_Discrepancies")
    ws_ai.append(iss_header)
    ws_ai.append(["[ARCHIVE-POINTER]", "2026-12-24", "레거시 분리 안내", "공통", "ARCHIVE", "안내", "", "", "아카이브안내", "2026-12-24"])
    for r in active_issues:
        ws_ai.append(r)

    wb_act.save(str(control_dir / "WW2_Archive_MASTER_CONTROL.xlsx"))


# ---------------------------------------------------------------------------
# 1. Unit tests for common utilities (Colab v1.3 compatibility)
# ---------------------------------------------------------------------------

def test_id_expansion_and_sha256():
    assert expand_source_ids("참고 [P1-S1~S3, P2-S5]") == ["P1-S1", "P1-S2", "P1-S3", "P2-S5"]
    assert expand_issue_ids("이슈 ISS-079~081 및 ISSUE-001~002") == [
        "ISS-079", "ISS-080", "ISS-081", "ISSUE-001", "ISSUE-002"
    ]
    assert len(sha256_short("cleaned_markdown sample")) == 16


def test_scale_score_strict_validation():
    assert parse_and_validate_scale_score("10") == (10, True)
    assert parse_and_validate_scale_score("1") == (1, True)
    assert parse_and_validate_scale_score("7점") == (7, True)
    assert parse_and_validate_scale_score("null") == (None, True)
    assert parse_and_validate_scale_score("미확정 (null)") == (None, True)
    assert parse_and_validate_scale_score("0") == (0, False)
    assert parse_and_validate_scale_score("11") == (11, False)
    assert parse_and_validate_scale_score("매우 큼") == (None, False)


# ---------------------------------------------------------------------------
# 2. Synthetic end-to-end tests across all 6 category groups + Hard Gates
# ---------------------------------------------------------------------------

def test_full_track_b_synthetic_pipeline_and_supplements(tmp_path: Path):
    repo = tmp_path / "repo"
    raw_dir = tmp_path / "raw" / "02_track_b_countries"
    ctrl_dir = tmp_path / "control"
    ensure_workspace_dirs(repo)

    # 6 category-group synthetic fixtures (including 2-part split doc DE_01-tanks!)
    index_rows = [
        [1, "DE", "독일", "01", "전차", "DE_01-tanks", "germany/01-tanks.md", "completed", "Finalized", "https://docs.google.com/document/d/p1/edit", "20000", "2026-12-16", ""],
        [7, "DE", "독일", "07", "전투 인물", "DE_07-combat-personnel", "germany/07-combat-personnel.md", "completed", "Finalized", "", "15000", "2026-12-16", ""],
        [10, "DE", "독일", "10", "영상자료", "DE_10-speech-videos", "germany/10-speech-videos.md", "completed", "Finalized", "", "12000", "2026-12-16", ""],
        [13, "DE", "독일", "13", "당시 지명", "DE_13-historical-place-names", "germany/13-historical-place-names.md", "completed", "Finalized", "", "12000", "2026-12-16", ""],
        [16, "DE", "독일", "16", "개전 공업단지", "DE_16-industrial-centers-start", "germany/16-industrial-centers-start.md", "completed", "Finalized", "", "12000", "2026-12-16", ""],
        [17, "DE", "독일", "17", "종전 공업단지", "DE_17-industrial-centers-end", "germany/17-industrial-centers-end.md", "completed", "Finalized", "", "12000", "2026-12-17", ""],
        [20, "DE", "독일", "20", "육군 교리", "DE_20-army-doctrine", "germany/20-army-doctrine.md", "completed", "Finalized", "", "12000", "2026-12-17", ""],
    ]

    # Active overrides archive ISSUE-002 from open -> resolved
    archive_issues = [
        ["ISSUE-001", "2026-12-16", "수치불일치", "조사 B", "DE_01-tanks_part1", "Tiger I 생산량", "1,347 vs 1,355대", "BA-MA 원장 대조", "미해결", ""],
        ["ISSUE-002", "2026-12-16", "원문검증", "조사 B", "DE_01-tanks_part2", "Maus 시제차", "2대 차체", "확인 대기", "미해결", ""],
    ]
    active_issues = [
        ["ISSUE-002", "2026-12-24", "원문검증", "조사 B", "DE_01-tanks_part2", "Maus 시제차", "2대 차체 확정", "확인 완료", "해결", "2026-12-24"],
        ["ISSUE-003", "2026-12-24", "아카이브검증", "조사 B", "DE_10-speech-videos", "스포츠궁전 영상", "카탈로그 ID 확인", "Bundesarchiv 조회", "보류(사람 검토 필요)", ""],
    ]
    _create_control_workbooks(ctrl_dir, index_rows, archive_issues, active_issues)

    # Cat 01 Part 1 (with Google Docs <w:sdt> dropdown + pipe inside cell!)
    _create_docx(
        raw_dir / "germany" / "DE_01-tanks_part1.docx",
        "DE_01-tanks_part1: 독일 전차 Part 1",
        [("순번", "1"), ("최종 수정일", "2026-12-16")],
        [
            ("h1", "1. 제식 양산 전차군"),
            ("table", (
                ["기종명", "생산기업", "실전 투입", "주무장 / 장갑 / 성능", "생산량", "운용국가", "특징", "아카이브 사진 식별자"],
                [["Pz.Kpfw. VI Tiger (Sd.Kfz. 181)", "Henschel & Sohn", "1942-08", "8.8cm KwK 36 | 전면 100mm", "1,347대", "독일", "중전차 [P1-S1]", "BArch Bild 101I-299-1805-16"]],
            )),
        ],
        [["S1", "Panzer Tracts No. 6", "Jentz", "1997", "ISBN-097", "p.12", "2차 인용"]],
        [["Tiger I 총생산량", "S1: 1,347대 / 기타: 1,355대", "시제차 포함 여부"]],
        ["[ISSUE-001] Tiger I 최종 인도 대수 원장 대조 필요"],
        inject_sdt_in_first_table=True,
    )
    # Cat 01 Part 2 (Prototype + Paper Project)
    _create_docx(
        raw_dir / "germany" / "DE_01-tanks_part2.docx",
        "DE_01-tanks_part2: 독일 전차 Part 2",
        [("순번", "1"), ("최종 수정일", "2026-12-16")],
        [
            ("h1", "2. 시제품 및 설계 기획안"),
            ("table", (
                ["기종명", "생산기업", "실전 투입", "주무장 / 장갑 / 성능", "생산량", "운용국가", "특징", "아카이브 사진 식별자"],
                [
                    ["Panzer VIII Maus (시제품)", "Porsche / Krupp", "미투입", "12.8cm KwK 44", "시제 2대", "독일", "초중전차 시제차", "미확인"],
                    ["E-100 (설계 기획안)", "Adlerwerke", "미투입", "계획안", "차체 미완성", "독일", "페이퍼 프로젝트", "미확인"],
                ],
            )),
        ],
        [["S1", "Special Panzer Variants", "Spielberger", "1993", "ISBN-098", "p.44", "메타데이터 확인"]],
        [],
        ["[ISSUE-002] Maus 시제차 2대 차체 확인"],
    )
    # Cat 07 Personnel
    _create_docx(
        raw_dir / "germany" / "DE_07-combat-personnel.docx",
        "DE_07-combat-personnel",
        [("순번", "7"), ("최종 수정일", "2026-12-16")],
        [
            ("h1", "1. 육군 야전 지휘관"),
            ("table", (
                ["성명 (생몰년)", "최종 계급 / 공식 직책명", "주요 보직 기간", "전쟁 수행 기여도 및 핵심 작전", "관련 사건사고", "아카이브 사진 식별자"],
                [["에리히 폰 만슈타인 (Erich von Manstein, 1887~1973)", "야전원수 / 남부집단군 사령관", "1942~1944", "프랑스 아르덴 돌파 및 하르코프 역습", "라이헤나우 명령 관련 논란", "BArch Bild 183-H01757"]],
            )),
        ],
        [["S1", "Lost Victories", "Manstein", "1955", "ISBN-1", "p.10", "2차 인용"]],
        [],
        [],
    )
    # Cat 10 Speech Videos
    _create_docx(
        raw_dir / "germany" / "DE_10-speech-videos.docx",
        "DE_10-speech-videos",
        [("순번", "10"), ("최종 수정일", "2026-12-16")],
        [
            ("h1", "1. 연설 영상자료 검증표"),
            ("table", (
                ["연설명 / 영상명", "일자 및 장소", "연설자", "자료 분류", "아카이브 기관 및 카탈로그 ID", "검증 상태", "역사적 맥락"],
                [["총력전 연설 (Sportpalast)", "1943-02-18 베를린", "요제프 괴벨스", "당대 원본 실사", "Bundesarchiv Filmarchiv BSP-1943-02", "메타데이터 기반(사람 검토 필요)", "스탈린그라드 패배 직후"]],
            )),
        ],
        [["S1", "Bundesarchiv Filmarchiv", "BArch", "1943", "BSP-1943-02", "Reel 1", "메타데이터 확인"]],
        [],
        ["[ISSUE-003] 스포츠궁전 원본 필름 열람 검증"],
    )
    # Cat 13 Historical Place Names
    _create_docx(
        raw_dir / "germany" / "DE_13-historical-place-names.docx",
        "DE_13-historical-place-names",
        [("순번", "13"), ("최종 수정일", "2026-12-16")],
        [
            ("h1", "1. 구제국 동부 상실 지역 지명 대조표"),
            ("table", (
                ["당시 공식 지명 (원어 / 한글)", "당시 소속 행정구역", "현대 대응 명칭 (원어 / 국가)", "지명 변경 이력", "전략적 중요성"],
                [["Königsberg (쾨니히스베르크)", "동프로이센주", "Kaliningrad (칼리닌그라드 / 러시아)", "1946년 소련 개명", "발트해 부동항 핵심 거점"]],
            )),
        ],
        [["S1", "Ostpreußen Atlas", "BArch", "1939", "Map-1", "p.3", "원문 열람"]],
        [],
        [],
    )
    # Cat 16 & 17 Facilities (valid 1..10 + null + opening vs ending comparison)
    _create_docx(
        raw_dir / "germany" / "DE_16-industrial-centers-start.docx",
        "DE_16-industrial-centers-start",
        [("순번", "16"), ("최종 수정일", "2026-12-16")],
        [
            ("h1", "1. 1939-09 개전 공업단지 평가"),
            ("table", (
                ["순번", "공업단지명", "당시 명칭 / 현대 지명", "핵심 기능", "규모 요약", "운영 시기", "규모 점수", "RUBRIC 근거"],
                [
                    ["01", "루르-라인 공업벨트", "Ruhrgebiet / 에센·도르트문트", "석탄·제철", "생산 비중 65%", "19세기~1945-04", "10", "지표 A·B 초과"],
                    ["02", "페네뮌데 연구소", "Peenemünde / 페네뮌데", "로켓 실험", "미확정", "1937~1945", "null", "정량 근거 부족"],
                ],
            )),
        ],
        [["S1", "USSBS Report No. 3", "USSBS", "1945", "USSBS-3", "p.5", "2차 인용"]],
        [],
        [],
    )
    _create_docx(
        raw_dir / "germany" / "DE_17-industrial-centers-end.docx",
        "DE_17-industrial-centers-end",
        [("순번", "17"), ("최종 수정일", "2026-12-17")],
        [
            ("h1", "1. 1945-05 종전 공업단지 평가"),
            ("table", (
                ["순번", "공업단지명", "당시 명칭 / 현대 지명", "1939-09 점수", "1945-05 상태", "1945-05 점수", "변동 사유"],
                [
                    ["01", "루르-라인 공업벨트", "Ruhrgebiet / 에센·도르트문트", "10", "미군 포위 점령·운송 붕괴", "3", "-7"],
                    ["02", "페네뮌데 연구소", "Peenemünde / 페네뮌데", "null", "소개 및 폐쇄", "1", "기능 상실"],
                ],
            )),
        ],
        [["S1", "USSBS Report No. 3", "USSBS", "1945", "USSBS-3", "p.9", "2차 인용"]],
        [],
        [],
    )
    # Cat 20 Military Doctrine
    _create_docx(
        raw_dir / "germany" / "DE_20-army-doctrine.docx",
        "DE_20-army-doctrine",
        [("순번", "20"), ("최종 수정일", "2026-12-17")],
        [
            ("h1", "1. 핵심 교범 및 군사 사상"),
            ("p", "H.Dv. 300 Truppenführung 기반 임무형 지휘 [참조: DE_01-tanks]."),
            ("h1", "2. 실제 작전 적용 사례 (성공 사례)"),
            ("p", "1940년 프랑스 전역 아르덴 돌파."),
            ("h1", "3. 교리 한계 및 실패 사례"),
            ("p", "모스크바 공세 보급 한계."),
        ],
        [["S1", "H.Dv. 300", "OKH", "1933", "BA-MA RHD 4/300", "p.1", "2차 인용"]],
        [],
        [],
    )

    # Pre-seed a `status: verified` photo entry to verify it is NEVER overwritten or deleted!
    verified_entry = {
        "ent-de-01-001-verified-lock": {
            "status": "verified",
            "image_url": "https://upload.wikimedia.org/example/tiger_verified.jpg",
            "archive_id": "File:Tiger_I_verified.jpg",
            "credit": "Bundesarchiv",
            "license": "CC-BY-SA-3.0",
        }
    }
    write_media_yaml(verified_entry, repo / "media" / "entity_photos.yaml", "test")

    # Pre-seed a post-research supplement override (must NOT modify canonical .md!)
    supp_path = repo / "content" / "supplements" / "track_b" / "ISSUE-001_verified.md"
    supp_path.write_text(
        '---\nissue_id: "ISSUE-001"\ntarget_doc: "DE_01-tanks"\ngithub_path: "germany/01-tanks.md"\nverified_at: "2026-12-25"\nsources: ["BA-MA RH 10/141"]\n---\n\n'
        "1차 원장 대조 결과 Tiger I 정규 양산 인도량은 1,347대로 확정되었다.\n",
        encoding="utf-8",
    )

    # Run Stages B1 -> B5
    s1 = run_stage1_preflight(raw_dir.parent, ctrl_dir, repo_root=repo)
    assert s1["report"]["summary"]["matched_docs"] == 7
    assert s1["report"]["summary"]["matched_parts"] == 8

    s2 = run_stage2_merge(s1["matched_docs"], ctrl_dir, repo_root=repo)
    for audit in s2["audit_results"]:
        assert audit["status"] == "PASS"
        assert audit["docx_retention_pct"] == 100.0
        assert audit["split_retention_pct"] == 100.0
        assert audit["body_retention_pct"] == 100.0
        assert audit["table_column_mismatches"] == 0
        assert audit["orphan_lines_count"] == 0

    # Verify Google Docs <w:sdt> dropdown text was captured and IGNORED_OPTION was NOT!
    tanks_md = (repo / "content" / "track_b_countries" / "germany" / "01-tanks.md").read_text(encoding="utf-8")
    assert "Henschel & Sohn" in tanks_md
    assert "IGNORED_OPTION" not in tanks_md
    assert "P1-S1" in tanks_md and "P2-S1" in tanks_md
    assert '<a id="tb-de-01-' in tanks_md
    assert check_table_column_consistency(tanks_md) == []
    # Canonical .md must NOT contain supplement override body
    assert "정규 양산 인도량은 1,347대로 확정되었다" not in tanks_md

    s3 = run_stage3_extract(s2["merged_outputs"], repo_root=repo)
    by_type = s3["entities_index"]["by_type"]
    assert by_type["equipment"] == 3
    assert by_type["person"] == 1
    assert by_type["speech_video"] == 1
    assert by_type["historical_place"] == 1
    assert by_type["facility"] == 4
    # Check deployment_status classification on Cat 01
    tanks_json = json.loads((repo / "data" / "track_b" / "full_json" / "germany" / "01-tanks.json").read_text(encoding="utf-8"))
    dep_statuses = [it["deployment_status"] for it in tanks_json["structured"]["items"]]
    assert dep_statuses == ["제식", "시제품", "계획"]
    # Check Cat 10 video classification & human review flag
    vid_json = json.loads((repo / "data" / "track_b" / "full_json" / "germany" / "10-speech-videos.json").read_text(encoding="utf-8"))
    assert vid_json["structured"]["items"][0]["classification"] == "당대 원본"
    assert vid_json["structured"]["items"][0]["needs_human_review"] is True
    # Check Cat 13 place aliases
    assert "칼리닌그라드" in s3["place_aliases"]["lookup"]
    assert "königsberg" in s3["place_aliases"]["lookup"]
    # Check Cat 16 vs 17 comparison
    comp = s3["entities_index"]["industrial_comparisons"]["germany"]
    assert comp["matched_pairs_count"] == 2
    assert comp["facilities"][0]["delta"] == -7

    # Stage B4: verify active overrides archive (ISSUE-002 resolved, ISSUE-001 & ISSUE-003 pending) & verified photo lock
    s4 = run_stage4_media_and_issues(
        s3["full_jsons"], s3["entities_index"], s2["manifest_entries"],
        s2["master_issues_map"], s2["sync_meta"], repo_root=repo, fetch_photos=False,
    )
    assert s4["verified_photos_preserved"] == 1
    verified_after = load_verified_media_yaml(repo / "media" / "entity_photos.yaml")
    assert verified_after["ent-de-01-001-verified-lock"] == verified_entry["ent-de-01-001-verified-lock"]
    assert (repo / "issues" / "pending" / "track_b" / "ISSUE-001.md").exists()
    assert (repo / "issues" / "pending" / "track_b" / "ISSUE-003.md").exists()
    assert not (repo / "issues" / "pending" / "track_b" / "ISSUE-002.md").exists()

    # Stage B5: verify supplement override is combined into dist_data/wiki_search_index.json!
    s5 = run_stage5_build_and_audit(
        s3["full_jsons"], s3["entities_index"], s3["place_aliases"],
        s2["audit_results"], s4, s2["sync_meta"], ctrl_dir, repo_root=repo,
    )
    assert s5["wiki_stats"]["supplements_applied"] == 1
    wiki_idx = json.loads((repo / "dist_data" / "wiki_search_index.json").read_text(encoding="utf-8"))
    tanks_wiki = next(d for d in wiki_idx["documents"] if d["doc_id"] == "DE_01-tanks")
    assert len(tanks_wiki["supplements"]) == 1
    assert "1,347대로 확정" in tanks_wiki["supplements"][0]["body_markdown"]


def test_preflight_blocks_empty_docx_and_missing_part(tmp_path: Path):
    repo = tmp_path / "repo"
    raw_dir = tmp_path / "raw" / "02_track_b_countries"
    ctrl_dir = tmp_path / "control"
    ensure_workspace_dirs(repo)

    index_rows = [
        [1, "DE", "독일", "01", "전차", "DE_01-tanks", "germany/01-tanks.md", "completed", "", "", "", "2026-12-16", ""],
        [4, "DE", "독일", "04", "항공기", "DE_04-aircraft", "germany/04-aircraft.md", "completed", "", "", "", "2026-12-16", ""],
    ]
    _create_control_workbooks(ctrl_dir, index_rows, [], [])

    # 1) Empty (< 1KB) .docx file
    empty_p = raw_dir / "germany" / "DE_01-tanks.docx"
    empty_p.parent.mkdir(parents=True, exist_ok=True)
    empty_p.write_bytes(b"tiny")

    # 2) Missing part 2 (_part1 and _part3 without _part2)
    _create_docx(raw_dir / "germany" / "DE_04-aircraft_part1.docx", "P1", [], [("p", "part1")], [], [], [])
    _create_docx(raw_dir / "germany" / "DE_04-aircraft_part3.docx", "P3", [], [("p", "part3")], [], [], [])

    with pytest.raises(PreflightError) as exc_info:
        run_stage1_preflight(raw_dir.parent, ctrl_dir, repo_root=repo, allow_partial=False)
    msg = str(exc_info.value)
    assert "EMPTY_DOCX_FILE" in msg
    assert "MISSING_PART_NUMBER" in msg

    # With --allow-partial, it succeeds cleanly with 0 matched docs and detailed error report
    res_partial = run_stage1_preflight(raw_dir.parent, ctrl_dir, repo_root=repo, allow_partial=True)
    assert res_partial["report"]["summary"]["empty_files_count"] == 1
    assert res_partial["report"]["summary"]["gap_part_docs_count"] == 1


def test_scale_score_hard_gate_rejects_zero_and_invalid(tmp_path: Path):
    repo = tmp_path / "repo"
    raw_dir = tmp_path / "raw" / "02_track_b_countries"
    ctrl_dir = tmp_path / "control"
    ensure_workspace_dirs(repo)

    index_rows = [
        [16, "DE", "독일", "16", "개전 공업단지", "DE_16-industrial-centers-start", "germany/16-industrial-centers-start.md", "completed", "", "", "", "2026-12-16", ""],
    ]
    _create_control_workbooks(ctrl_dir, index_rows, [], [])
    _create_docx(
        raw_dir / "germany" / "DE_16-industrial-centers-start.docx",
        "DE_16",
        [("순번", "16")],
        [
            ("h1", "1. 평가표"),
            ("table", (
                ["순번", "공업단지명", "규모 점수"],
                [["01", "불법 0점 단지", "0"]],
            )),
        ],
        [], [], [],
    )
    s1 = run_stage1_preflight(raw_dir.parent, ctrl_dir, repo_root=repo)
    s2 = run_stage2_merge(s1["matched_docs"], ctrl_dir, repo_root=repo)
    with pytest.raises(ScaleScoreValidationError):
        run_stage3_extract(s2["merged_outputs"], repo_root=repo)


def test_stage2_track_a_cli_with_skip_track_b(tmp_path: Path):
    """Verify Stage 2 CLI (--mode track-a --skip-track-b) preserves Track B and builds A<->B backlinks."""
    repo = tmp_path / "repo"
    ensure_workspace_dirs(repo)
    # Existing Track B canonical doc that must NOT be overwritten
    tb_md = repo / "content" / "track_b_countries" / "germany" / "01-tanks.md"
    tb_md.write_text("# Sentinel Track B Canonical Doc\n", encoding="utf-8")

    # Track A synthetic monthly .docx referencing [참조: DE_01-tanks]
    ta_raw = tmp_path / "full_drive_raw" / "01_track_a_timeline" / "1936"
    _create_docx(
        ta_raw / "1936-03.docx",
        "1936-03",
        [("대상 월", "1936-03"), ("최종 수정일", "2026-12-25")],
        [
            ("h1", "[1936-03-01 ~ 1936-03-07]"),
            ("h2", "1. 군사 작전·전투"),
            ("p", "- **날짜·지역:** 1936-03-07, 라인란트"),
            ("p", "- **사건명:** 라인란트 재무장"),
            ("p", "- **배경 및 원인:** 베르사유 조약 파기 [참조: DE_01-tanks]"),
            ("p", "- **결과:** 독일군 무혈 진주"),
            ("p", "- **출처 식별:** [S1]"),
        ],
        [["S1", "DGFP Vol. C", "Auswärtiges Amt", "1936", "DGFP-C", "p.10", "원문 열람"]],
        [],
        [],
    )
    ctrl_dir = tmp_path / "control"
    _create_control_workbooks(ctrl_dir, [], [], [])

    rc = run_cli_main([
        "--mode", "track-a",
        "--input", str(tmp_path / "full_drive_raw"),
        "--control", str(ctrl_dir),
        "--repo-root", str(repo),
        "--skip-track-b",
    ])
    assert rc == 0
    # Track B sentinel completely untouched
    assert tb_md.read_text(encoding="utf-8") == "# Sentinel Track B Canonical Doc\n"
    # Track A outputs & bidirectional backlinks created
    assert (repo / "content" / "track_a_timeline" / "1936" / "1936-03.md").exists()
    assert (repo / "data" / "track_a" / "ai_digest" / "1936" / "1936-03_digest.json").exists()
    bl = json.loads((repo / "dist_data" / "backlinks.json").read_text(encoding="utf-8"))
    assert "DE_01-tanks" in bl["b_to_a"]
    assert bl["stats"]["track_a_events_with_b_refs"] == 1


# ---------------------------------------------------------------------------
# 3. Repository-level integration tests on the real 154-doc Track B build
# ---------------------------------------------------------------------------

def test_real_repository_ci_gates_and_wiki_build():
    assert check_audit_reports(REPO_ROOT) == []
    assert check_index_path_consistency(REPO_ROOT) == []
    assert check_scale_scores(REPO_ROOT) == []
    wiki_res = build_and_verify_wiki(REPO_ROOT, check_only=True)
    assert wiki_res["docs"] >= 154
    assert wiki_res["entities"] > 1000
    assert wiki_res["place_aliases"] > 100
    assert wiki_res["photos_summary"]["total_entries"] > 0


def test_wiki_dist_contains_nojekyll_marked_and_relative_paths():
    res = build_and_verify_wiki(REPO_ROOT, check_only=False)
    assert res["built_dist"] is True
    dist_dir = REPO_ROOT / "web" / "wiki" / "dist"
    assert (dist_dir / ".nojekyll").exists()
    assert (dist_dir / "vendor" / "marked.min.js").exists()
    assert (dist_dir / "data" / "entity_photos.json").exists()
    assert (dist_dir / "data" / "supplements.json").exists()
    assert (dist_dir / "data" / "backlinks.json").exists()
    photos_json = json.loads((dist_dir / "data" / "entity_photos.json").read_text(encoding="utf-8"))
    assert photos_json["summary"]["auto_fetched"] > 0


# ---------------------------------------------------------------------------
# 4. Control Excel 3-Workbook Merger & Track A Merger unit + repo tests
# ---------------------------------------------------------------------------

def test_merge_control_excels_three_workbook_priority(tmp_path: Path):
    """Verify Active > 2nd Archive > 1st Archive priority and 3-group backlog classification."""
    from pipelines.common.merge_control_excels import merge_control_excels

    repo = tmp_path / "repo"
    ctrl = tmp_path / "control"
    ensure_workspace_dirs(repo)
    ctrl.mkdir(parents=True, exist_ok=True)

    log_hdr = ["로그ID", "작업일시", "조사모드", "대상문서", "세부작업", "상태"]
    iss_hdr = [
        "이슈ID", "등록일", "유형", "관련트랙", "관련문서",
        "항목/주제", "상세내용 및 출처별 수치", "원인분석 / 검증방법", "상태", "해결일",
    ]

    def _save_wb(fname: str, logs: list, issues: list, include_extra: bool = False) -> None:
        wb = openpyxl.Workbook()
        ws_l = wb.active
        ws_l.title = "Research_Log"
        ws_l.append(log_hdr)
        for r in logs:
            ws_l.append(r)
        ws_i = wb.create_sheet("Issues_and_Discrepancies")
        ws_i.append(iss_hdr)
        for r in issues:
            ws_i.append(r)
        if include_extra:
            ws_c = wb.create_sheet("Cursor_Control")
            ws_c.append(["항목", "현재 값"])
            ws_c.append(["버전", "active"])
        wb.save(str(ctrl / fname))

    # 1st archive (oldest)
    _save_wb(
        "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22.xlsx",
        [["LOG-001", "2026-12-20", "조사 A", "1936-01", "초안", "in_progress"]],
        [
            ["ISS-001", "2026-12-20", "수치불일치", "조사 A", "1936-01", "병력 수", "1만 vs 2만", "대조", "미해결", ""],
            ["ISS-002", "2026-12-20", "영상검증", "조사 A", "1936-02", "뉴스릴", "필름 확인", "아카이브", "미해결", ""],
            ["ISSUE-001", "2026-12-20", "원문미열람", "조사 B", "DE_01-tanks", "원장", "미열람", "열람 필요", "미해결", ""],
        ],
    )
    # 2nd archive (middle — overrides LOG-001 & ISS-002)
    _save_wb(
        "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24.xlsx",
        [["LOG-001", "2026-12-23", "조사 A", "1936-01", "2차 보완", "completed"]],
        [
            ["ISS-002", "2026-12-23", "아카이브/영상검증", "조사 A", "1936-02", "뉴스릴", "카탈로그 확인", "BArch", "보류", ""],
            ["ISS-003", "2026-12-23", "원문미열람", "조사 A", "1936-03", "문서 미열람", "2차 인용", "원문 확인", "미해결", ""],
        ],
    )
    # Active (newest — overrides ISS-001 -> resolved)
    _save_wb(
        "WW2_Archive_MASTER_CONTROL.xlsx",
        [["LOG-002", "2026-12-25", "조사 A", "1945-12", "마감", "completed"]],
        [
            ["ISS-001", "2026-12-25", "수치불일치", "조사 A", "1936-01", "병력 수", "1.5만 확정", "1차 사료 확인", "해결", "2026-12-25"],
        ],
        include_extra=True,
    )

    res = merge_control_excels(ctrl, repo_root=repo)
    assert res["research_log_summary"]["total_unique_logs"] == 2
    assert res["summary"]["total_unique_issues"] == 4
    assert (repo / "state" / "MASTER_CONTROL_MERGED.xlsx").exists()
    assert (repo / "issues" / "master_issues_all.json").exists()
    assert (repo / "issues" / "unverified_backlog.md").exists()

    master = json.loads((repo / "issues" / "master_issues_all.json").read_text(encoding="utf-8"))
    by_id = {it["issue_id"]: it for it in master["issues"]}
    # Active overrode 1st archive
    assert by_id["ISS-001"]["status"] == "resolved"
    assert by_id["ISS-001"]["source_sheet"] == "WW2_Archive_MASTER_CONTROL"
    # 2nd archive overrode 1st archive
    assert by_id["ISS-002"]["status"] == "hold"
    assert "2026-12-24" in by_id["ISS-002"]["source_sheet"]
    assert by_id["ISS-002"]["backlog_group"] == "아카이브/영상검증"
    assert by_id["ISS-003"]["backlog_group"] == "원문미열람"
    assert by_id["ISSUE-001"]["backlog_group"] == "원문미열람"

    backlog_md = (repo / "issues" / "unverified_backlog.md").read_text(encoding="utf-8")
    assert "## [수치불일치]" in backlog_md
    assert "## [아카이브/영상검증]" in backlog_md
    assert "## [원문미열람]" in backlog_md


def test_track_a_merger_skips_stubs_and_parses_bold_wrapped_fields(tmp_path: Path):
    """Verify empty stubs (< 1KB / _empty_stub_*) are excluded and bold-wrapped 사건명/전개 fields parse."""
    from pipelines.track_a.merge_and_convert import run_track_a_merge_and_convert

    repo = tmp_path / "repo"
    raw = tmp_path / "track_a_raw" / "1936_1945_monthly"
    ctrl = tmp_path / "control"
    ensure_workspace_dirs(repo)
    raw.mkdir(parents=True, exist_ok=True)
    _create_control_workbooks(ctrl, [], [], [])

    # 1) < 1KB stub
    (raw / "1936-01_part99.docx").write_bytes(b"tiny")
    # 2) Explicit _empty_stub_ file
    _create_docx(raw / "_empty_stub_1936-01.docx", "stub", [], [("p", "ignored")], [], [], [])
    # 3) Real monthly doc with bold-wrapped 사건명 and 전개 및 수단
    _create_docx(
        raw / "1936-05_part1.docx",
        "1936-05_part1",
        [("대상 월", "1936-05"), ("최종 수정일", "2026-12-25")],
        [
            ("h1", "[1936-05-01 ~ 1936-05-31]"),
            ("h2", "1. 군사 작전·전투"),
            ("p", "- **날짜·지역:** 1936-05-29 스페인 예스테"),
            ("p", "- **사건명: 예스테 농민 충돌 사건** — 스페인 내전 전야"),
            ("p", "- **전개 및 수단: 1936년 5월 29일** 민병대와 농민 충돌 발생"),
            ("p", "- **결과:** 18명 사망"),
            ("p", "- **출처 식별:** [S1]"),
        ],
        [["S1", "Spanish Civil War", "Preston", "1996", "ISBN-99", "p.50", "2차 인용"]],
        [],
        ["[ISS-010] 예스테 사상자 수치 교차 검증 필요"],
    )

    res = run_track_a_merge_and_convert(
        input_dir=tmp_path / "track_a_raw",
        control_dir=ctrl,
        repo_root=repo,
    )
    rep = res["report"]
    assert rep["pass_docs"] == 1
    assert rep["check_required_docs"] == 0
    assert len(rep["skipped_empty_stubs"]) == 2
    assert rep["summary"]["total_orphan_lines"] == 0

    digest = json.loads((repo / "data" / "track_a" / "ai_digest" / "1936" / "1936-05_digest.json").read_text(encoding="utf-8"))
    ev = digest["periods"][0]["events"][0]
    assert ev["title"].startswith("예스테 농민 충돌 사건")
    assert "**" not in ev["title"]
    assert ev["result"] == "18명 사망"
    assert ev["linked_issues"] == ["ISS-010"]


def test_real_repository_track_a_125_docs_hard_gate():
    """Verify the generated 125 Track A canonical docs, audit report, and digests pass all hard gates."""
    audit_path = REPO_ROOT / "reports" / "audit_report_track_a.json"
    audit = json.loads(audit_path.read_text(encoding="utf-8"))
    assert audit["docs_processed"] == 125
    assert audit["pass_docs"] == 125
    assert audit["check_required_docs"] == 0
    assert audit["all_pass"] is True
    summary = audit["summary"]
    assert summary["min_split_retention_pct"] == 100.0
    assert summary["min_body_retention_pct"] == 100.0
    assert summary["total_orphan_lines"] == 0
    assert summary["total_table_column_mismatches"] == 0

    digests = list((REPO_ROOT / "data" / "track_a" / "ai_digest").rglob("*_digest.json"))
    assert len(digests) == 125
    for dpath in digests:
        d = json.loads(dpath.read_text(encoding="utf-8"))
        for per in d.get("periods", []):
            for ev in per.get("events", []):
                assert (ev.get("title") or "").strip(), f"Empty title in {dpath.name}: {ev.get('event_id')}"


# ---------------------------------------------------------------------------
# 5. Track A Curations 100% Validation, Backlinks, Verified Photo Lock & Timeline Build
# ---------------------------------------------------------------------------

def test_timeline_photos_verified_lock_preserved(tmp_path: Path):
    """Ensure media/timeline_photos.yaml entries with status: verified are NEVER overwritten or deleted."""
    from pipelines.track_a.fetch_timeline_photos import (
        fetch_all_timeline_photos,
        load_existing_timeline_photos,
        write_timeline_photos_yaml,
    )

    repo = tmp_path / "repo"
    ensure_workspace_dirs(repo)
    cur_dir = repo / "curated" / "track_a" / "timeline_v2" / "1936"
    cur_dir.mkdir(parents=True, exist_ok=True)
    (cur_dir / "timeline_curation_1936-06_v2.json").write_text(
        json.dumps(
            {
                "schema_version": "2.0",
                "doc_id": "1936-06",
                "steps": [
                    {
                        "step_id": "1936-06-W1",
                        "date_badge": "1936.06 W1",
                        "spine_title": "테스트 주간",
                        "theaters": ["유럽"],
                        "media": {"status": "pending_fetch", "search_keywords": ["Leon Blum 1936"]},
                        "featured_tier3": [],
                        "accordion_tier12": [],
                    }
                ],
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    locked_entry = {
        "1936-06-W1": {
            "doc_id": "1936-06",
            "date_badge": "1936.06 W1",
            "spine_title": "테스트 주간",
            "status": "verified",
            "image_url": "https://upload.wikimedia.org/wikipedia/commons/verified_sample.jpg",
            "source_page_url": "https://commons.wikimedia.org/wiki/File:Verified.jpg",
            "archive_id": "File:Verified.jpg",
            "credit": "Curator",
            "license": "Public Domain",
            "caption": "Locked caption",
        }
    }
    write_timeline_photos_yaml(locked_entry, repo / "media" / "timeline_photos.yaml")

    res = fetch_all_timeline_photos(repo_root=repo, dry_run=True)
    assert res["verified_kept"] == 1
    after = load_existing_timeline_photos(repo / "media" / "timeline_photos.yaml")
    assert after["1936-06-W1"] == locked_entry["1936-06-W1"]


def test_live_markdown_edit_propagates_to_timeline_bundle(tmp_path: Path):
    """Verify direct edits to content/track_a_timeline/*.md propagate automatically into timeline JSON."""
    from web.timeline.build_timeline import parse_live_markdown_events

    md_path = tmp_path / "1936-06.md"
    md_path.write_text(
        '<a id="evt-1936-06-04-07"></a>\n'
        "#### [1936-06-04] 프랑스 블룸 내각\n"
        "- **날짜·지역:** 1936-06-04 파리\n"
        "- **사건명:** 프랑스 블룸 내각 출범\n"
        "- **배경 및 원인:** 수정된 최신 배경 서술 [참조: FR_08-political-personnel]\n"
        "- **결과:** 최신 결과 문장\n",
        encoding="utf-8",
    )
    parsed = parse_live_markdown_events(md_path)
    assert "evt-1936-06-04-07" in parsed
    assert "수정된 최신 배경 서술" in parsed["evt-1936-06-04-07"]["background"]
    assert parsed["evt-1936-06-04-07"]["result"] == "최신 결과 문장"


def test_real_repository_122_curations_backlinks_and_timeline_dist():
    """Verify all 122 curations pass 100% ID check, backlinks link A<->B, and timeline dist is complete."""
    from pipelines.track_a.validate_all_curations import validate_all_curations
    from web.timeline.build_timeline import build_timeline_site

    rep = validate_all_curations(REPO_ROOT, write_report=False)
    assert rep["all_pass"] is True
    assert rep["pass_curations"] == 122
    assert rep["summary"]["total_source_events"] == 4683
    assert rep["summary"]["min_coverage_pct"] == 100.0
    assert rep["summary"]["total_missing_ids"] == 0
    assert rep["summary"]["total_fabricated_ids"] == 0

    bl = json.loads((REPO_ROOT / "dist_data" / "backlinks.json").read_text(encoding="utf-8"))
    assert bl["stats"]["track_a_events_with_b_refs"] > 1000
    assert bl["stats"]["track_b_docs_referenced_by_a"] > 50

    tl_res = build_timeline_site(REPO_ROOT, check_only=True, refresh_backlinks=False)
    assert tl_res["periods"] == 122
    assert tl_res["steps"] == 483


# ---------------------------------------------------------------------------
# 6. Stage 4 Deep Research Brief Generator & Stage 5 Patch Applicator Tests
# ---------------------------------------------------------------------------

def test_dr_brief_generator_tiers_batch_caps_and_patch_apply(tmp_path: Path):
    """Verify T1/T2/T3 classification, batch caps (4/6/5), applied auto-detection, and Stage 5 patch apply."""
    from pipelines.common.apply_dr_patch import apply_incoming_patches
    from pipelines.common.generate_dr_briefs import classify_dr_tier, generate_dr_briefs

    repo = tmp_path / "repo"
    ensure_workspace_dirs(repo)
    (repo / "issues").mkdir(parents=True, exist_ok=True)
    (repo / "data" / "track_a" / "full_json" / "1936").mkdir(parents=True, exist_ok=True)
    (repo / "content" / "track_a_timeline" / "1936").mkdir(parents=True, exist_ok=True)

    # Sentinel canonical Track A .md that must NEVER be modified by Stage 4 or Stage 5!
    canon_md = repo / "content" / "track_a_timeline" / "1936" / "1936-01.md"
    canon_md.write_text("# Sentinel Canonical 1936-01\n", encoding="utf-8")

    # Minimal Track A full_json with 1 event + 1 source + 1 discrepancy
    (repo / "data" / "track_a" / "full_json" / "1936" / "1936-01.json").write_text(
        json.dumps(
            {
                "meta": {"doc_id": "1936-01"},
                "periods": [
                    {
                        "categories": [
                            {
                                "events": [
                                    {
                                        "event_id": "EVT-1936-01-001",
                                        "start_date": "1936-01-20",
                                        "category": "1. 군사 작전·전투",
                                        "title": "제1차 템비엔 전투",
                                        "date_region": "1936-01-20 에티오피아",
                                        "background": "병력 충돌 배경",
                                        "development": "전개 요약",
                                        "result": "결과 요약",
                                        "sources": ["S1"],
                                        "linked_issues": ["ISS-001"],
                                    }
                                ]
                            }
                        ]
                    }
                ],
                "verification": {
                    "sources": [
                        {
                            "source_id": "S1",
                            "title": "The Ethiopian War",
                            "author": "Angelo Del Boca",
                            "date": "1965",
                            "url_or_id": "ISBN-1",
                            "locator": "p.10",
                            "read_status": "2차 인용",
                        }
                    ],
                    "discrepancies": [
                        {"항목": "템비엔 병력", "출처별 수치": "3만 vs 5만", "차이 원인 분석": "증원 포함 여부"}
                    ],
                },
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    # 5 T1 open issues on same doc -> must split into 2 briefs (4 + 1)
    # 1 T2 archive photo issue, 1 T3 bulk unverified issue, 1 already resolved, 1 hold
    sample_issues = [
        {
            "issue_id": f"ISS-00{n}",
            "issue_type": "수치불일치",
            "track": "조사 A",
            "track_code": "A",
            "related_doc": "1936-01",
            "topic": f"템비엔 병력 수치 충돌 #{n}",
            "detail": "3만 vs 5만 명",
            "method": "전사 대조",
            "status": "open",
            "raw_status": "미해결",
            "backlog_group": "수치불일치",
        }
        for n in range(1, 6)
    ] + [
        {
            "issue_id": "ISSUE-010",
            "issue_type": "검증 대기",
            "track": "조사 B",
            "track_code": "B",
            "related_doc": "DE_01-tanks",
            "topic": "중전차 아카이브 사진 식별자 미확인",
            "detail": "Bundesarchiv(BArch Bild) 공식 카탈로그 ID 미기재",
            "method": "Bundesarchiv 조회",
            "status": "open",
            "raw_status": "미해결",
            "backlog_group": "원문미열람",
        },
        {
            "issue_id": "ISS-099",
            "issue_type": "원문검증필요",
            "track": "조사 A",
            "track_code": "A",
            "related_doc": "1936-01",
            "topic": "1936-01 핵심 1차·공식 전사 원문 대조",
            "detail": "본 구간은 외부 아카이브 원문 직접 열람 제한 세션에서 작성됨 — P1-S1~S10",
            "method": "1차 아카이브 대조",
            "status": "open",
            "raw_status": "미해결",
            "backlog_group": "원문미열람",
        },
        {
            "issue_id": "ISS-100",
            "issue_type": "수치불일치",
            "track": "조사 A",
            "track_code": "A",
            "related_doc": "1936-01",
            "topic": "이미 해결된 이슈",
            "detail": "확정됨",
            "method": "",
            "status": "resolved",
            "raw_status": "해결",
            "backlog_group": "수치불일치",
        },
        {
            "issue_id": "ISS-101",
            "issue_type": "원문검증필요",
            "track": "조사 A",
            "track_code": "A",
            "related_doc": "1936-01",
            "topic": "보류 이슈",
            "detail": "오프라인 필요",
            "method": "",
            "status": "hold",
            "raw_status": "보류(오프라인 사료 필요)",
            "backlog_group": "원문미열람",
        },
    ]
    assert classify_dr_tier(sample_issues[0]) == "T1_discrepancy_fact"
    assert classify_dr_tier(sample_issues[5]) == "T2_archive_media"
    assert classify_dr_tier(sample_issues[6]) == "T3_bulk_unverified"

    (repo / "issues" / "master_issues_all.json").write_text(
        json.dumps({"issues": sample_issues}, ensure_ascii=False), encoding="utf-8"
    )

    m1 = generate_dr_briefs(repo)
    assert m1["summary"]["total_open_issues"] == 7
    assert m1["summary"]["skipped_resolved_issues"] == 1
    assert m1["summary"]["skipped_hold_issues"] == 1
    # 5 T1 -> 2 briefs (4 + 1), 1 T2 -> 1 brief, 1 T3 -> 1 brief = 4 briefs total
    assert m1["summary"]["total_briefs"] == 4
    t1_briefs = [b for b in m1["briefs"] if b["tier"] == "T1_discrepancy_fact"]
    assert [b["issue_count"] for b in t1_briefs] == [4, 1]
    assert (repo / "tools" / "brief_launcher.html").exists()

    # Check brief content includes targeted excerpt & mandatory 4 rules
    b1_md = (repo / "tools" / "briefs" / "T1_discrepancy_fact" / "DR-T1-A-0001.md").read_text(encoding="utf-8")
    assert "EVT-1936-01-001" in b1_md
    assert "Angelo Del Boca" in b1_md
    assert "템비엔 병력" in b1_md
    assert "### [ISS-001] 최종 검증 패치" in b1_md

    # Simulate completed Deep Research report placed in patches/incoming/DR-T1-A-0002.md (for ISS-005)
    (repo / "patches" / "incoming" / "DR-T1-A-0002.md").write_text(
        "### [ISS-005] 최종 검증 패치\n"
        "- **판정:** `resolved`\n"
        "- **검증 요약:** 1차 전사 대조로 3만 5천 명 확인.\n"
        "- **수정·보강 문구:**\n  > 확정 병력 35,000명.\n",
        encoding="utf-8",
    )
    patch_res = apply_incoming_patches(repo_root=repo, dry_run=False, refresh_briefs=True)
    assert patch_res["files_applied"] == 1
    assert patch_res["patches_resolved"] == 1
    assert (repo / "content" / "supplements" / "track_a" / "ISS-005_verified.md").exists()
    assert (repo / "patches" / "applied" / "DR-T1-A-0002.md").exists()
    # Canonical .md is 100% untouched!
    assert canon_md.read_text(encoding="utf-8") == "# Sentinel Canonical 1936-01\n"

    # Re-generated manifest automatically excluded newly resolved ISS-005 (7 -> 6 open issues, 4 -> 3 briefs)
    m2 = json.loads((repo / "tools" / "briefs_manifest.json").read_text(encoding="utf-8"))
    assert m2["summary"]["total_open_issues"] == 6
    assert m2["summary"]["skipped_resolved_issues"] == 2
    assert m2["summary"]["total_briefs"] == 3


def test_real_repository_dr_briefs_and_launcher():
    """Verify real generated tools/briefs/, briefs_manifest.json, and brief_launcher.html meet all caps & rules."""
    manifest_path = REPO_ROOT / "tools" / "briefs_manifest.json"
    launcher_path = REPO_ROOT / "tools" / "brief_launcher.html"
    assert manifest_path.exists()
    assert launcher_path.exists()

    m = json.loads(manifest_path.read_text(encoding="utf-8"))
    s = m["summary"]
    assert 0 < s["total_open_issues"] <= 2328
    assert s["skipped_resolved_issues"] >= 70
    assert s["total_briefs"] > 500
    caps = {"T1_discrepancy_fact": 4, "T2_archive_media": 6, "T3_bulk_unverified": 5}
    for b in m["briefs"]:
        assert b["issue_count"] <= caps[b["tier"]], f"Batch cap exceeded in {b['brief_id']}"
        assert (REPO_ROOT / b["brief_file"]).exists()




