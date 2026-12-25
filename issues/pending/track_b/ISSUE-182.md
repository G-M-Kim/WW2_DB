---
issue_id: "ISSUE-182"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-18"
related_doc: "FR_04-aircraft_part2"
github_path: "france/04-aircraft.md"
canonical_md_path: "content/track_b_countries/france/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-182_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-182] 자유프랑스·해방군 폭격·정찰부대(B-26·Halifax·Boston·F-5) 총 공여 대수·소티·투하량·손실 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-182`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-18
- **원본 문서 경로:** `content/track_b_countries/france/04-aircraft.md`
- **관련 문서/파트:** `FR_04-aircraft_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1er CATAC B-26 Marauder(약 250~270+기·4,800+소티·10,000t+), RAF 배속 Halifax No. 346·347(약 80~100+기 순환·2,900+소티·8,000~9,000t·손실 40~46기), No. 342 Lorraine Boston/B-25 및 GR II/33 F-5 Lightning 세부 통계의 순환 보충·OTU·중단 소티 집계 차이

## 3. 원인 분석 및 권장 검증 방법
RAF Bomber Command(UK TNA AIR 27)·NARA Lend-Lease 원장·SHD Vincennes 부대 전사 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-182]
1. 대상 정본 문서: FR_04-aircraft_part2 (france/04-aircraft.md)
2. 검증 주제: 자유프랑스·해방군 폭격·정찰부대(B-26·Halifax·Boston·F-5) 총 공여 대수·소티·투하량·손실 1차 대조
3. 미해결/불일치 쟁점:
1er CATAC B-26 Marauder(약 250~270+기·4,800+소티·10,000t+), RAF 배속 Halifax No. 346·347(약 80~100+기 순환·2,900+소티·8,000~9,000t·손실 40~46기), No. 342 Lorraine Boston/B-25 및 GR II/33 F-5 Lightning 세부 통계의 순환 보충·OTU·중단 소티 집계 차이
4. 권장 검증 방법 및 1차 사료:
RAF Bomber Command(UK TNA AIR 27)·NARA Lend-Lease 원장·SHD Vincennes 부대 전사 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-182_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-182"
  target_doc: "FR_04-aircraft_part2"
  github_path: "france/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
