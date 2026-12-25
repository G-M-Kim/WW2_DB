---
issue_id: "ISSUE-441"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-20"
related_doc: "US_03-naval-vessels_part1"
github_path: "united-states/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/united-states/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-441_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-441] BuShips 전시 피해복구 보고서(NARA RG 19) 기준 South Dakota 과달카날 피탄 수·기리시마 명중탄 및 항모 손실 세부 검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-441`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/03-naval-vessels.md`
- **관련 문서/파트:** `US_03-naval-vessels_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
제2차 과달카날 해전 South Dakota 당대 보고 42발 피탄 vs BuShips 실측 26~27발, Washington 16인치 기리시마 명중 9~20발 편차, 및 Lexington·Yorktown·Princeton·Franklin·Bunker Hill 손상 통제·전사자 세부 수치 대조 필요

## 3. 원인 분석 및 권장 검증 방법
NARA RG 19 BuShips War Damage Reports 원문 및 공식 전사 부록 대조를 통한 1차 수치 검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-441]
1. 대상 정본 문서: US_03-naval-vessels_part1 (united-states/03-naval-vessels.md)
2. 검증 주제: BuShips 전시 피해복구 보고서(NARA RG 19) 기준 South Dakota 과달카날 피탄 수·기리시마 명중탄 및 항모 손실 세부 검증
3. 미해결/불일치 쟁점:
제2차 과달카날 해전 South Dakota 당대 보고 42발 피탄 vs BuShips 실측 26~27발, Washington 16인치 기리시마 명중 9~20발 편차, 및 Lexington·Yorktown·Princeton·Franklin·Bunker Hill 손상 통제·전사자 세부 수치 대조 필요
4. 권장 검증 방법 및 1차 사료:
NARA RG 19 BuShips War Damage Reports 원문 및 공식 전사 부록 대조를 통한 1차 수치 검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-441_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-441"
  target_doc: "US_03-naval-vessels_part1"
  github_path: "united-states/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
