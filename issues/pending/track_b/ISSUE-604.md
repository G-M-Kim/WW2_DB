---
issue_id: "ISSUE-604"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-21"
related_doc: "JP_04-aircraft_part1"
github_path: "japan/04-aircraft.md"
canonical_md_path: "content/track_b_countries/japan/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-604_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-604] 제로센·Ki-61/Ki-100 전환 기체·Ki-84 최고속력·N1K1-J/N1K2-J·J2M·Ki-27 생산량 및 제원 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-604`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-21
- **원본 문서 경로:** `content/track_b_countries/japan/04-aircraft.md`
- **관련 문서/파트:** `JP_04-aircraft_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
제로센(10,094 vs 10,449 vs 10,939대 — A6M2-N·연습전 산입 여부), Ki-61(3,078 vs 3,159대, Ki-100 전환 275대 중복 경계), Ki-84 최고속력(일본 공식 624~631 vs TAIC 130옥탄 687km/h), N1K1-J/2-J(1,422~1,435대)·J2M(476 vs 621대)·Ki-27(3,368~3,386대) 편차

## 3. 원인 분석 및 권장 검증 방법
수상·연습 파생형 포함 기준, 엔진 미장착 전환 기체 중복 집계, 전시 저옥탄 연료 vs 전후 미군 고옥탄 시험 조건 및 1945년 공습·분산 중 미인도기 완공 판정 차이 1차 사료 검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-604]
1. 대상 정본 문서: JP_04-aircraft_part1 (japan/04-aircraft.md)
2. 검증 주제: 제로센·Ki-61/Ki-100 전환 기체·Ki-84 최고속력·N1K1-J/N1K2-J·J2M·Ki-27 생산량 및 제원 대조
3. 미해결/불일치 쟁점:
제로센(10,094 vs 10,449 vs 10,939대 — A6M2-N·연습전 산입 여부), Ki-61(3,078 vs 3,159대, Ki-100 전환 275대 중복 경계), Ki-84 최고속력(일본 공식 624~631 vs TAIC 130옥탄 687km/h), N1K1-J/2-J(1,422~1,435대)·J2M(476 vs 621대)·Ki-27(3,368~3,386대) 편차
4. 권장 검증 방법 및 1차 사료:
수상·연습 파생형 포함 기준, 엔진 미장착 전환 기체 중복 집계, 전시 저옥탄 연료 vs 전후 미군 고옥탄 시험 조건 및 1945년 공습·분산 중 미인도기 완공 판정 차이 1차 사료 검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-604_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-604"
  target_doc: "JP_04-aircraft_part1"
  github_path: "japan/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
