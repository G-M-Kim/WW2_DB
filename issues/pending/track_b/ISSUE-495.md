---
issue_id: "ISSUE-495"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-20"
related_doc: "US_07-combat-personnel_part2"
github_path: "united-states/07-combat-personnel.md"
canonical_md_path: "content/track_b_countries/united-states/07-combat-personnel.md"
supplement_target_path: "content/supplements/track_b/ISSUE-495_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-495] 잠수함 에이스 JANAC/전시 전과·부요 마루 사건·레이테만 전문·태풍 코브라 손실·펠렐리우 사상률 교차검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-495`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/07-combat-personnel.md`
- **관련 문서/파트:** `US_07-combat-personnel_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
오케인 24척(93,824톤) vs 33척·플래키 17척(95,160톤) vs 29척, 1943-01 부요 마루 총 사망 약 282명(인도인 포로 195명 포함) 세부 분리, 1944-12 태풍 코브라 사망 775~802명(약 790명), 1944-09 펠렐리우 제1해병연대 사상률 56% 및 1944-10 레이테만 홀시-킨케이드-니미츠 전문 원문

## 3. 원인 분석 및 권장 검증 방법
전시 목시 보고 대 JANAC 1947 공식 대조, 해군 사문위원회(Court of Inquiry) 판정 원문 및 USMC 공식 사상 통계 원표 직접 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-495]
1. 대상 정본 문서: US_07-combat-personnel_part2 (united-states/07-combat-personnel.md)
2. 검증 주제: 잠수함 에이스 JANAC/전시 전과·부요 마루 사건·레이테만 전문·태풍 코브라 손실·펠렐리우 사상률 교차검증
3. 미해결/불일치 쟁점:
오케인 24척(93,824톤) vs 33척·플래키 17척(95,160톤) vs 29척, 1943-01 부요 마루 총 사망 약 282명(인도인 포로 195명 포함) 세부 분리, 1944-12 태풍 코브라 사망 775~802명(약 790명), 1944-09 펠렐리우 제1해병연대 사상률 56% 및 1944-10 레이테만 홀시-킨케이드-니미츠 전문 원문
4. 권장 검증 방법 및 1차 사료:
전시 목시 보고 대 JANAC 1947 공식 대조, 해군 사문위원회(Court of Inquiry) 판정 원문 및 USMC 공식 사상 통계 원표 직접 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-495_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-495"
  target_doc: "US_07-combat-personnel_part2"
  github_path: "united-states/07-combat-personnel.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
