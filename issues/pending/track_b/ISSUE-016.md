---
issue_id: "ISSUE-016"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "검증 대기"
registered_date: "2026-12-16"
related_doc: "DE_01-tanks"
github_path: "germany/01-tanks.md"
canonical_md_path: "content/track_b_countries/germany/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-016_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-016] 1943-09 이후 독일군 접수·신규생산 이탈리아제 전차·세모벤테 월별 인수 통계 검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-016`
- **상태:** `open` (미해결)
- **유형:** 검증 대기
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/01-tanks.md`
- **관련 문서/파트:** `DE_01-tanks`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
M15/42·P40(약 100여 대, 상당수 무엔진 고정포대 전환) 및 Semovente 75/18·75/34·75/46·105/25(약 300대 이상)의 정확한 접수·신규생산 구분 통계 1차 사료 교차검증 미완료

## 3. 원인 분석 및 권장 검증 방법
북부 이탈리아 안살도·피아트 공장 독일 군수감독관 보고서 및 이탈리아·독일 1차 사료 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-016]
1. 대상 정본 문서: DE_01-tanks (germany/01-tanks.md)
2. 검증 주제: 1943-09 이후 독일군 접수·신규생산 이탈리아제 전차·세모벤테 월별 인수 통계 검증
3. 미해결/불일치 쟁점:
M15/42·P40(약 100여 대, 상당수 무엔진 고정포대 전환) 및 Semovente 75/18·75/34·75/46·105/25(약 300대 이상)의 정확한 접수·신규생산 구분 통계 1차 사료 교차검증 미완료
4. 권장 검증 방법 및 1차 사료:
북부 이탈리아 안살도·피아트 공장 독일 군수감독관 보고서 및 이탈리아·독일 1차 사료 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-016_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-016"
  target_doc: "DE_01-tanks"
  github_path: "germany/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
