---
issue_id: "ISSUE-458"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-20"
related_doc: "US_04-aircraft_part2"
github_path: "united-states/04-aircraft.md"
canonical_md_path: "content/track_b_countries/united-states/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-458_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-458] USSBS(NARA RG 243)·미·소 랜드리스 기록(NARA RG 18/342) 기준 폭격 실적·손실률 및 대소 A-20/B-25 실수령 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-458`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/04-aircraft.md`
- **관련 문서/파트:** `US_04-aircraft_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
B-17 유럽 투하량(약 64만 톤)·B-26 제9항공군 손실률(0.5% 미만)·B-29 기아 작전 기뢰 12,000발 실적 및 대소 A-20(선적 3,125 vs 실수령 2,908 vs 공군 단독 2,771기)·B-25(862기) 집계 편차 존재

## 3. 원인 분석 및 권장 검증 방법
NARA RG 243 USSBS 요약보고서 및 NARA RG 18/342 대소 랜드리스 인수 원장 대조를 통한 1차 수치 검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-458]
1. 대상 정본 문서: US_04-aircraft_part2 (united-states/04-aircraft.md)
2. 검증 주제: USSBS(NARA RG 243)·미·소 랜드리스 기록(NARA RG 18/342) 기준 폭격 실적·손실률 및 대소 A-20/B-25 실수령 대조
3. 미해결/불일치 쟁점:
B-17 유럽 투하량(약 64만 톤)·B-26 제9항공군 손실률(0.5% 미만)·B-29 기아 작전 기뢰 12,000발 실적 및 대소 A-20(선적 3,125 vs 실수령 2,908 vs 공군 단독 2,771기)·B-25(862기) 집계 편차 존재
4. 권장 검증 방법 및 1차 사료:
NARA RG 243 USSBS 요약보고서 및 NARA RG 18/342 대소 랜드리스 인수 원장 대조를 통한 1차 수치 검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-458_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-458"
  target_doc: "US_04-aircraft_part2"
  github_path: "united-states/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
