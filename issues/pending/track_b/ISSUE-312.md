---
issue_id: "ISSUE-312"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-19"
related_doc: "GB_04-aircraft_part1"
github_path: "united-kingdom/04-aircraft.md"
canonical_md_path: "content/track_b_countries/united-kingdom/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-312_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-312] 1944년 V-1 비행폭탄 기종별 요격 격추 수 및 Tempest V·Spitfire XIV의 독일 Me 262 격추 교차검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-312`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/04-aircraft.md`
- **관련 문서/파트:** `GB_04-aircraft_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1944년 V-1 요격 추계(Tempest V ~638발 · Mosquito ~428발 · Spitfire XIV ~300발 · Meteor 13~14발) 및 1944~45년 Tempest V(약 20기)·Spitfire XIV의 Me 262 격추·본토항공전 Hurricane/Spitfire 격추 비율(60% vs 35~40%)을 2차 문헌(P1-S4·P1-S6·P1-S7) 기준으로 수록

## 3. 원인 분석 및 권장 검증 방법
Air Ministry 전투보고서(TNA Kew AIR 27) 및 루프트바페 일자별 손실 장부 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-312]
1. 대상 정본 문서: GB_04-aircraft_part1 (united-kingdom/04-aircraft.md)
2. 검증 주제: 1944년 V-1 비행폭탄 기종별 요격 격추 수 및 Tempest V·Spitfire XIV의 독일 Me 262 격추 교차검증
3. 미해결/불일치 쟁점:
1944년 V-1 요격 추계(Tempest V ~638발 · Mosquito ~428발 · Spitfire XIV ~300발 · Meteor 13~14발) 및 1944~45년 Tempest V(약 20기)·Spitfire XIV의 Me 262 격추·본토항공전 Hurricane/Spitfire 격추 비율(60% vs 35~40%)을 2차 문헌(P1-S4·P1-S6·P1-S7) 기준으로 수록
4. 권장 검증 방법 및 1차 사료:
Air Ministry 전투보고서(TNA Kew AIR 27) 및 루프트바페 일자별 손실 장부 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-312_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-312"
  target_doc: "GB_04-aircraft_part1"
  github_path: "united-kingdom/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
