---
issue_id: "ISSUE-042"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_04-aircraft_part2"
github_path: "germany/04-aircraft.md"
canonical_md_path: "content/track_b_countries/germany/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-042_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-042] Part 2 폭격기·급강하폭격기·지상공격기군 세부 형별 생산·개조(Umbau) 수량 차이

## 1. 기본 정보
- **이슈 ID:** `ISSUE-042`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/04-aircraft.md`
- **관련 문서/파트:** `DE_04-aircraft_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
He 111 약 6,508~7,300대, Ju 88 전체 15,000~15,183대 중 폭격기형(A/S) 약 9,122대(개조 분리 차이), Ju 87 약 6,000~6,500대(G형 208~228대), Hs 123 약 250~265대(구문헌 1,000대 오류), Hs 129 B 약 865~878대, He 177 약 1,146~1,169대

## 3. 원인 분석 및 권장 검증 방법
전전 민간·초기형 및 수출분·재생기(Reparatur) 합산 기준, Ju 88 A의 야간전투기·정찰기·Mistel 개조(Umbau) 분리, Ju 87 D→G 현장 개조 및 말기 미인수 기체 포함 기준 차이. BA-MA RL 3 RLM 인수 원장, USSBS, Green·Nowarra 원문 표 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-042]
1. 대상 정본 문서: DE_04-aircraft_part2 (germany/04-aircraft.md)
2. 검증 주제: Part 2 폭격기·급강하폭격기·지상공격기군 세부 형별 생산·개조(Umbau) 수량 차이
3. 미해결/불일치 쟁점:
He 111 약 6,508~7,300대, Ju 88 전체 15,000~15,183대 중 폭격기형(A/S) 약 9,122대(개조 분리 차이), Ju 87 약 6,000~6,500대(G형 208~228대), Hs 123 약 250~265대(구문헌 1,000대 오류), Hs 129 B 약 865~878대, He 177 약 1,146~1,169대
4. 권장 검증 방법 및 1차 사료:
전전 민간·초기형 및 수출분·재생기(Reparatur) 합산 기준, Ju 88 A의 야간전투기·정찰기·Mistel 개조(Umbau) 분리, Ju 87 D→G 현장 개조 및 말기 미인수 기체 포함 기준 차이. BA-MA RL 3 RLM 인수 원장, USSBS, Green·Nowarra 원문 표 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-042_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-042"
  target_doc: "DE_04-aircraft_part2"
  github_path: "germany/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
