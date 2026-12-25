---
issue_id: "ISSUE-296"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_02-other-armored-vehicles_part2"
github_path: "united-kingdom/02-other-armored-vehicles.md"
canonical_md_path: "content/track_b_countries/united-kingdom/02-other-armored-vehicles.md"
supplement_target_path: "content/supplements/track_b/ISSUE-296_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-296] Universal/Loyd Carrier 국가별 생산량 및 미국 공여 Half-Track·LVT Buffalo·Staghound Mk III 수령 통계 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-296`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/02-other-armored-vehicles.md`
- **관련 문서/파트:** `GB_02-other-armored-vehicles_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Universal Carrier 총생산(85,000~99,000 vs 미국 T16·호주·뉴질랜드 합산 ~113,000대), 미국 공여 Half-Track(5,000~7,000대+, M14 1,605대 포함), LVT Buffalo(유럽 500~600대 vs 영연방 650대+), Staghound Mk III(32 vs 100대) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
미국 T16·초기형 합산 범위, 영국 경유 연합군 재배정분·M14 개조분, 호주군 수령 LVT 합산 및 개조 계획 대 전선 인도 차이. TNA Kew WO 194·Postan·U.S. War Dept(1946, P2-S3) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-296]
1. 대상 정본 문서: GB_02-other-armored-vehicles_part2 (united-kingdom/02-other-armored-vehicles.md)
2. 검증 주제: Universal/Loyd Carrier 국가별 생산량 및 미국 공여 Half-Track·LVT Buffalo·Staghound Mk III 수령 통계 1차 대조
3. 미해결/불일치 쟁점:
Universal Carrier 총생산(85,000~99,000 vs 미국 T16·호주·뉴질랜드 합산 ~113,000대), 미국 공여 Half-Track(5,000~7,000대+, M14 1,605대 포함), LVT Buffalo(유럽 500~600대 vs 영연방 650대+), Staghound Mk III(32 vs 100대) 편차 확인
4. 권장 검증 방법 및 1차 사료:
미국 T16·초기형 합산 범위, 영국 경유 연합군 재배정분·M14 개조분, 호주군 수령 LVT 합산 및 개조 계획 대 전선 인도 차이. TNA Kew WO 194·Postan·U.S. War Dept(1946, P2-S3) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-296_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-296"
  target_doc: "GB_02-other-armored-vehicles_part2"
  github_path: "united-kingdom/02-other-armored-vehicles.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
