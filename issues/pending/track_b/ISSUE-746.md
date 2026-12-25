---
issue_id: "ISSUE-746"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-23"
related_doc: "IT_04-aircraft_part1"
github_path: "italy/04-aircraft.md"
canonical_md_path: "content/track_b_countries/italy/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-746_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24"
---

# [ISSUE-746] 이탈리아 주요 전투기(CR.42·C.202·G.55·Re.2005·Re.2002·Re.2001) 공장별·휴전 전후 생산 대수 편차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-746`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-23
- **원본 문서 경로:** `content/track_b_countries/italy/04-aircraft.md`
- **관련 문서/파트:** `IT_04-aircraft_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
CR.42(1,781 vs 1,817기, 독일 통제 LW 포함 여부), C.202(1,100~1,150 vs 1,200기, C.205V 전환분 분리), G.55(휴전 전 30~35 · 전시 274 vs 전후 조립 포함 300기+), Re.2005(37 vs 48기), Re.2002(휴전 전 149 vs 독일 통제 포함 225~260기), Re.2001(237 vs 252기) 대조

## 3. 원인 분석 및 권장 검증 방법
USAM 공식 통계 및 공장별(Macchi·Breda·Fiat·Reggiane·SAI Ambrosini) MM 시리얼 납품 대장 1차 사료 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-746]
1. 대상 정본 문서: IT_04-aircraft_part1 (italy/04-aircraft.md)
2. 검증 주제: 이탈리아 주요 전투기(CR.42·C.202·G.55·Re.2005·Re.2002·Re.2001) 공장별·휴전 전후 생산 대수 편차 대조
3. 미해결/불일치 쟁점:
CR.42(1,781 vs 1,817기, 독일 통제 LW 포함 여부), C.202(1,100~1,150 vs 1,200기, C.205V 전환분 분리), G.55(휴전 전 30~35 · 전시 274 vs 전후 조립 포함 300기+), Re.2005(37 vs 48기), Re.2002(휴전 전 149 vs 독일 통제 포함 225~260기), Re.2001(237 vs 252기) 대조
4. 권장 검증 방법 및 1차 사료:
USAM 공식 통계 및 공장별(Macchi·Breda·Fiat·Reggiane·SAI Ambrosini) MM 시리얼 납품 대장 1차 사료 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-746_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-746"
  target_doc: "IT_04-aircraft_part1"
  github_path: "italy/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
