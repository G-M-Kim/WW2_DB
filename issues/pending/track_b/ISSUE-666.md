---
issue_id: "ISSUE-666"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-22"
related_doc: "JP_11-military-industry_part1"
github_path: "japan/11-military-industry.md"
canonical_md_path: "content/track_b_countries/japan/11-military-industry.md"
supplement_target_path: "content/supplements/track_b/ISSUE-666_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24"
---

# [ISSUE-666] Part 1 핵심 산업 통계 편차(나카지마 엔진 36,400 vs 46,000기, 전시 트럭 연도별 생산 원표, 1944-12 도난카이 지진 대 B-29 폭격 손실 분리) 교차검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-666`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-22
- **원본 문서 경로:** `content/track_b_countries/japan/11-military-industry.md`
- **관련 문서/파트:** `JP_11-military-industry_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
나카지마 엔진 총생산(36,400 vs 46,000기), 전시 항공기 총계(69,888 vs 76,320기), 전시 트럭(1941 정점 4.2~4.65만 대 vs 1944 2.1만 대), 도난카이 지진 vs B-29 폭격 손실 비중 편차

## 3. 원인 분석 및 권장 검증 방법
집계 시작 시점·시제/부품 포함 기준 및 USSBS·《전사총서》 1차 통계 원표 직접 교차 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-666]
1. 대상 정본 문서: JP_11-military-industry_part1 (japan/11-military-industry.md)
2. 검증 주제: Part 1 핵심 산업 통계 편차(나카지마 엔진 36,400 vs 46,000기, 전시 트럭 연도별 생산 원표, 1944-12 도난카이 지진 대 B-29 폭격 손실 분리) 교차검증
3. 미해결/불일치 쟁점:
나카지마 엔진 총생산(36,400 vs 46,000기), 전시 항공기 총계(69,888 vs 76,320기), 전시 트럭(1941 정점 4.2~4.65만 대 vs 1944 2.1만 대), 도난카이 지진 vs B-29 폭격 손실 비중 편차
4. 권장 검증 방법 및 1차 사료:
집계 시작 시점·시제/부품 포함 기준 및 USSBS·《전사총서》 1차 통계 원표 직접 교차 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-666_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-666"
  target_doc: "JP_11-military-industry_part1"
  github_path: "japan/11-military-industry.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
