---
issue_id: "ISSUE-483"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-20"
related_doc: "US_06-essential-technology_part2"
github_path: "united-states/06-essential-technology.md"
canonical_md_path: "content/track_b_countries/united-states/06-essential-technology.md"
supplement_target_path: "content/supplements/track_b/ISSUE-483_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-483] 노르덴 생산/비용·VT 근접신관 배분·Mk 24 Fido 전과·Jeep/대소트럭·리버티선 취성파괴 통계 편차

## 1. 기본 정보
- **이슈 ID:** `ISSUE-483`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/06-essential-technology.md`
- **관련 문서/파트:** `US_06-essential-technology_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Norden 72,000 vs 90,000대($11억 vs $15억), VT 신관 1,800만~2,200만 발·효율 3~4배 vs 5~7배, Mk 24 Fido 격침 31~37척, Jeep 639,245 vs 647,925대·대소 트럭 375,000 vs 409,000대, 리버티선 완전절단 침몰 12 vs 19척

## 3. 원인 분석 및 권장 검증 방법
계약/부품/설비 회계 범위, 합동 격침 귀속(BdU 기록), 선적 vs 수령 및 전시 vs 전후 파단 사고 집계 기준 차이를 1차 원문 통계표(P2-S1~S8) 직접 대조해 확정 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-483]
1. 대상 정본 문서: US_06-essential-technology_part2 (united-states/06-essential-technology.md)
2. 검증 주제: 노르덴 생산/비용·VT 근접신관 배분·Mk 24 Fido 전과·Jeep/대소트럭·리버티선 취성파괴 통계 편차
3. 미해결/불일치 쟁점:
Norden 72,000 vs 90,000대($11억 vs $15억), VT 신관 1,800만~2,200만 발·효율 3~4배 vs 5~7배, Mk 24 Fido 격침 31~37척, Jeep 639,245 vs 647,925대·대소 트럭 375,000 vs 409,000대, 리버티선 완전절단 침몰 12 vs 19척
4. 권장 검증 방법 및 1차 사료:
계약/부품/설비 회계 범위, 합동 격침 귀속(BdU 기록), 선적 vs 수령 및 전시 vs 전후 파단 사고 집계 기준 차이를 1차 원문 통계표(P2-S1~S8) 직접 대조해 확정 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-483_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-483"
  target_doc: "US_06-essential-technology_part2"
  github_path: "united-states/06-essential-technology.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
