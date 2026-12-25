---
issue_id: "ISSUE-608"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-21"
related_doc: "JP_04-aircraft_part2"
github_path: "japan/04-aircraft.md"
canonical_md_path: "content/track_b_countries/japan/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-608_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-608] 1식 육공 G4M·4식 중폭 Ki-67·99식 함폭 D3A·은하 P1Y·Ki-48/51 생산량 및 인도양 급강하 명중률 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-608`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-21
- **원본 문서 경로:** `content/track_b_countries/japan/04-aircraft.md`
- **관련 문서/파트:** `JP_04-aircraft_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
G4M(2,435 vs 2,446대, G6M1 산입 기준), Ki-67(698 vs 767대, Ki-109·특공형 포함 경계), D3A(1,486 vs 1,495대 및 인도양 명중률 일본 상보 80~88% vs 재검증 60~80%대), P1Y(1,002 vs 1,102대, 극광 야전 포함), Ki-48(1,977 vs 1,997대)·Ki-51(2,385 vs 2,389대) 편차

## 3. 원인 분석 및 권장 검증 방법
수송/방공/야전/정찰 파생형 중복 집계 경계, 1945년 공습·분산 공장 미인도기 판정 기준 및 급강하폭격 직격·지근탄 판정 기준 차이 1차 사료 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-608]
1. 대상 정본 문서: JP_04-aircraft_part2 (japan/04-aircraft.md)
2. 검증 주제: 1식 육공 G4M·4식 중폭 Ki-67·99식 함폭 D3A·은하 P1Y·Ki-48/51 생산량 및 인도양 급강하 명중률 대조
3. 미해결/불일치 쟁점:
G4M(2,435 vs 2,446대, G6M1 산입 기준), Ki-67(698 vs 767대, Ki-109·특공형 포함 경계), D3A(1,486 vs 1,495대 및 인도양 명중률 일본 상보 80~88% vs 재검증 60~80%대), P1Y(1,002 vs 1,102대, 극광 야전 포함), Ki-48(1,977 vs 1,997대)·Ki-51(2,385 vs 2,389대) 편차
4. 권장 검증 방법 및 1차 사료:
수송/방공/야전/정찰 파생형 중복 집계 경계, 1945년 공습·분산 공장 미인도기 판정 기준 및 급강하폭격 직격·지근탄 판정 기준 차이 1차 사료 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-608_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-608"
  target_doc: "JP_04-aircraft_part2"
  github_path: "japan/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
