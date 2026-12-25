---
issue_id: "ISSUE-045"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_04-aircraft_part3"
github_path: "germany/04-aircraft.md"
canonical_md_path: "content/track_b_countries/germany/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-045_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-045] Part 3 정찰·해상·수송·글라이더·훈련기군 생산·개조량 및 공수 손실 통계 차이

## 1. 기본 정보
- **이슈 ID:** `ISSUE-045`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/04-aircraft.md`
- **관련 문서/파트:** `DE_04-aircraft_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Ju 52/3m 약 4,835~4,845대(스탈린그라드 총손실 488~495대 중 Ju 52 약 266대), Me 321(200)+Me 323(198~213) 및 Go 242(1,528)/Go 244(개조 133+신조 41) 개조 중복, Go 145 약 1,182대(구문헌 9,900대 오류), Ju 88/188 정찰형 분리 집계 차이

## 3. 원인 분석 및 권장 검증 방법
전전 민간형·점령지 생산 합산, 글라이더→동력기 개조(Umbau)·환원 중복, 스탈린그라드 불시착 폐기·유기기 포함 기준 차이. BA-MA RL 3 RLM 인수 원장, Green·Nowarra·Hayward 원문 표 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-045]
1. 대상 정본 문서: DE_04-aircraft_part3 (germany/04-aircraft.md)
2. 검증 주제: Part 3 정찰·해상·수송·글라이더·훈련기군 생산·개조량 및 공수 손실 통계 차이
3. 미해결/불일치 쟁점:
Ju 52/3m 약 4,835~4,845대(스탈린그라드 총손실 488~495대 중 Ju 52 약 266대), Me 321(200)+Me 323(198~213) 및 Go 242(1,528)/Go 244(개조 133+신조 41) 개조 중복, Go 145 약 1,182대(구문헌 9,900대 오류), Ju 88/188 정찰형 분리 집계 차이
4. 권장 검증 방법 및 1차 사료:
전전 민간형·점령지 생산 합산, 글라이더→동력기 개조(Umbau)·환원 중복, 스탈린그라드 불시착 폐기·유기기 포함 기준 차이. BA-MA RL 3 RLM 인수 원장, Green·Nowarra·Hayward 원문 표 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-045_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-045"
  target_doc: "DE_04-aircraft_part3"
  github_path: "germany/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
