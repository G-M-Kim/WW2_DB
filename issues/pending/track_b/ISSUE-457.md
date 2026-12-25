---
issue_id: "ISSUE-457"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-20"
related_doc: "US_04-aircraft_part2"
github_path: "united-states/04-aircraft.md"
canonical_md_path: "content/track_b_countries/united-states/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-457_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-457] USAAF Statistical Digest(P2-S4)·Swanborough(P2-S1)·모노그래프(P2-S3/S6) 미국 폭격기·공격기 공장별 생산량 원문 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-457`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/04-aircraft.md`
- **관련 문서/파트:** `US_04-aircraft_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
B-24(18,482 vs PB4Y-2 포함 19,221기, 포드 6,792+1,893 키트)·B-29(VJ-Day 3,760 vs 최종 3,970기)·B-25(9,816 vs 9,984기)·A-26(2,452 vs 2,503기)·Vengeance(1,528 vs 1,931기) 공장별 인수 수치를 2차 인용·메타데이터 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
USAAF Statistical Digest(1945-12) 및 Swanborough·Blue·Wolf 원문 생산표 직접 열람으로 공장별·형식별 인수 수치 교차검증 후 열람 상태 갱신

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-457]
1. 대상 정본 문서: US_04-aircraft_part2 (united-states/04-aircraft.md)
2. 검증 주제: USAAF Statistical Digest(P2-S4)·Swanborough(P2-S1)·모노그래프(P2-S3/S6) 미국 폭격기·공격기 공장별 생산량 원문 대조
3. 미해결/불일치 쟁점:
B-24(18,482 vs PB4Y-2 포함 19,221기, 포드 6,792+1,893 키트)·B-29(VJ-Day 3,760 vs 최종 3,970기)·B-25(9,816 vs 9,984기)·A-26(2,452 vs 2,503기)·Vengeance(1,528 vs 1,931기) 공장별 인수 수치를 2차 인용·메타데이터 상태로 수록
4. 권장 검증 방법 및 1차 사료:
USAAF Statistical Digest(1945-12) 및 Swanborough·Blue·Wolf 원문 생산표 직접 열람으로 공장별·형식별 인수 수치 교차검증 후 열람 상태 갱신

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-457_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-457"
  target_doc: "US_04-aircraft_part2"
  github_path: "united-states/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
