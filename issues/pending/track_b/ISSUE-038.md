---
issue_id: "ISSUE-038"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_04-aircraft_part1"
github_path: "germany/04-aircraft.md"
canonical_md_path: "content/track_b_countries/germany/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-038_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-038] 주간·중·야간전투기군(Part 1) 세부 형별 생산량 및 재생(Reparatur) 분리 기준 차이

## 1. 기본 정보
- **이슈 ID:** `ISSUE-038`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/04-aircraft.md`
- **관련 문서/파트:** `DE_04-aircraft_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Bf 109 약 33,000~33,984대(일부 34,800+대), Fw 190 약 20,000~20,051대(A 13,291·D 1,700~1,805·F/G 4,900~5,000), Ta 152 43~69대, He 219 268~294대, Bf 110 6,050~6,170대, Me 210 350~550대, Me 410 1,160~1,189대, Ju 88C/R/G 약 3,964대

## 3. 원인 분석 및 권장 검증 방법
1945년 봄 공장 미인수 출고분·손상기 재생(Reparatur) 중복 계상·동맹국 면허생산(헝가리·루마니아) 포함 및 폭격기→야간전투기 개조(Umbau) 분리 기준 차이. BA-MA RL 3 RLM 인수 원장, USSBS 보고서, Green·Nowarra 원문 표 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-038]
1. 대상 정본 문서: DE_04-aircraft_part1 (germany/04-aircraft.md)
2. 검증 주제: 주간·중·야간전투기군(Part 1) 세부 형별 생산량 및 재생(Reparatur) 분리 기준 차이
3. 미해결/불일치 쟁점:
Bf 109 약 33,000~33,984대(일부 34,800+대), Fw 190 약 20,000~20,051대(A 13,291·D 1,700~1,805·F/G 4,900~5,000), Ta 152 43~69대, He 219 268~294대, Bf 110 6,050~6,170대, Me 210 350~550대, Me 410 1,160~1,189대, Ju 88C/R/G 약 3,964대
4. 권장 검증 방법 및 1차 사료:
1945년 봄 공장 미인수 출고분·손상기 재생(Reparatur) 중복 계상·동맹국 면허생산(헝가리·루마니아) 포함 및 폭격기→야간전투기 개조(Umbau) 분리 기준 차이. BA-MA RL 3 RLM 인수 원장, USSBS 보고서, Green·Nowarra 원문 표 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-038_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-038"
  target_doc: "DE_04-aircraft_part1"
  github_path: "germany/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
