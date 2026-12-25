---
issue_id: "ISSUE-601"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-21"
related_doc: "JP_03-naval-vessels_part4"
github_path: "japan/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/japan/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-601_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-601] 다이하쓰·마루레·마루유 생산량, JANAC vs 방위연구소/USSBS 함정·상선 손실 집계 및 항공모함·접수 U보트 산입 기준 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-601`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-21
- **원본 문서 경로:** `content/track_b_countries/japan/03-naval-vessels.md`
- **관련 문서/파트:** `JP_03-naval-vessels_part4`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
다이하쓰(3,200 vs 6,000척+)·마루레(2,000 vs 3,000척+)·마루유(38 vs 40척+), JANAC(전투함 686척/196.5만t·상선 2,346척/861만 GRT) vs USSBS/일본 통계(880~890만 GRT), 해군 항모 25 vs 육군/특설 포함 30척, 독일 접수 U보트(이-501~506) 산입 여부 편차

## 3. 원인 분석 및 권장 검증 방법
500GRT vs 100GRT 집계 하한, 특설함·소형정·대파착저함 포함 기준, 1930~45 vs 1941~45 기준 연도 및 종전 시 미완성 반제품 산입 기준 차이 1차 사료 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-601]
1. 대상 정본 문서: JP_03-naval-vessels_part4 (japan/03-naval-vessels.md)
2. 검증 주제: 다이하쓰·마루레·마루유 생산량, JANAC vs 방위연구소/USSBS 함정·상선 손실 집계 및 항공모함·접수 U보트 산입 기준 대조
3. 미해결/불일치 쟁점:
다이하쓰(3,200 vs 6,000척+)·마루레(2,000 vs 3,000척+)·마루유(38 vs 40척+), JANAC(전투함 686척/196.5만t·상선 2,346척/861만 GRT) vs USSBS/일본 통계(880~890만 GRT), 해군 항모 25 vs 육군/특설 포함 30척, 독일 접수 U보트(이-501~506) 산입 여부 편차
4. 권장 검증 방법 및 1차 사료:
500GRT vs 100GRT 집계 하한, 특설함·소형정·대파착저함 포함 기준, 1930~45 vs 1941~45 기준 연도 및 종전 시 미완성 반제품 산입 기준 차이 1차 사료 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-601_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-601"
  target_doc: "JP_03-naval-vessels_part4"
  github_path: "japan/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
