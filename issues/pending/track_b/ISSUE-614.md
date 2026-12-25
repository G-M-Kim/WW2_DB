---
issue_id: "ISSUE-614"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-21"
related_doc: "JP_04-aircraft_part4"
github_path: "japan/04-aircraft.md"
canonical_md_path: "content/track_b_countries/japan/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-614_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24"
---

# [ISSUE-614] 일본 전시 항공기 총생산량, 오카·키카·슈스이 제작량, 피아트 BR.20, Ki-83 최고속력 및 카미카제 전과 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-614`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-21
- **원본 문서 경로:** `content/track_b_countries/japan/04-aircraft.md`
- **관련 문서/파트:** `JP_04-aircraft_part4`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
전시 항공기 총생산(1941~45 USSBS 69,888 vs 개전~종전 ~65,800 vs 1939~45 79,123대), 오카(755 vs 852기)·키카(18~25기)·슈스이(7~10기), BR.20(82 vs 85대), Ki-83 최고속력(일본 704 vs 전후 미군 시험 762km/h), 카미카제 격침(34~47척)·손상(288~368척) 편차

## 3. 원인 분석 및 권장 검증 방법
집계 시작 시점(1939 vs 1941-01 vs 1941-12), 해외/특공기/글라이더/미인도기 산입 기준, 전시 저옥탄 vs 전후 고옥탄 시험 조건 및 통상 공습/특공 피해 경계 1차 사료 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-614]
1. 대상 정본 문서: JP_04-aircraft_part4 (japan/04-aircraft.md)
2. 검증 주제: 일본 전시 항공기 총생산량, 오카·키카·슈스이 제작량, 피아트 BR.20, Ki-83 최고속력 및 카미카제 전과 대조
3. 미해결/불일치 쟁점:
전시 항공기 총생산(1941~45 USSBS 69,888 vs 개전~종전 ~65,800 vs 1939~45 79,123대), 오카(755 vs 852기)·키카(18~25기)·슈스이(7~10기), BR.20(82 vs 85대), Ki-83 최고속력(일본 704 vs 전후 미군 시험 762km/h), 카미카제 격침(34~47척)·손상(288~368척) 편차
4. 권장 검증 방법 및 1차 사료:
집계 시작 시점(1939 vs 1941-01 vs 1941-12), 해외/특공기/글라이더/미인도기 산입 기준, 전시 저옥탄 vs 전후 고옥탄 시험 조건 및 통상 공습/특공 피해 경계 1차 사료 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-614_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-614"
  target_doc: "JP_04-aircraft_part4"
  github_path: "japan/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
