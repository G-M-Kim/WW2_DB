---
issue_id: "ISSUE-858"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-25"
related_doc: "SU_01-tanks_part1"
github_path: "soviet-union/01-tanks.md"
canonical_md_path: "content/track_b_countries/soviet-union/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-858_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-858] 1941-06-22 소련 전차 총보유(22,600 vs 23,106 vs 25,000+대) 및 T-26·BT-7·T-60·T-50 공장별 최종 생산량 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-858`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-25
- **원본 문서 경로:** `content/track_b_countries/soviet-union/01-tanks.md`
- **관련 문서/파트:** `SU_01-tanks_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1941-06-22 바르바로사 개전 당일 소련 전차 총보유(22,600 vs 23,106 vs 25,000+대) 세부 차종별 가동률, T-26(11,218 vs 12,000대)·BT-7 계열(5,328 vs 5,753대)·T-60(5,720 vs 6,292대)·T-50(65 vs 75대) 공장별 최종 생산 원표 대조

## 3. 원인 분석 및 권장 검증 방법
TsAMO 공식 재적 통계(Krivosheev·Meltyukhov)와 공장별 출고 원장(Svirin·Kolomiets) 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-858]
1. 대상 정본 문서: SU_01-tanks_part1 (soviet-union/01-tanks.md)
2. 검증 주제: 1941-06-22 소련 전차 총보유(22,600 vs 23,106 vs 25,000+대) 및 T-26·BT-7·T-60·T-50 공장별 최종 생산량 대조
3. 미해결/불일치 쟁점:
1941-06-22 바르바로사 개전 당일 소련 전차 총보유(22,600 vs 23,106 vs 25,000+대) 세부 차종별 가동률, T-26(11,218 vs 12,000대)·BT-7 계열(5,328 vs 5,753대)·T-60(5,720 vs 6,292대)·T-50(65 vs 75대) 공장별 최종 생산 원표 대조
4. 권장 검증 방법 및 1차 사료:
TsAMO 공식 재적 통계(Krivosheev·Meltyukhov)와 공장별 출고 원장(Svirin·Kolomiets) 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-858_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-858"
  target_doc: "SU_01-tanks_part1"
  github_path: "soviet-union/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
