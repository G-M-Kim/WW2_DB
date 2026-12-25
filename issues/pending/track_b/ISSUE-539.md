---
issue_id: "ISSUE-539"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-20"
related_doc: "US_14-territory"
github_path: "united-states/14-territory.md"
canonical_md_path: "content/track_b_countries/united-states/14-territory.md"
supplement_target_path: "content/supplements/track_b/ISSUE-539_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-539] UN TTPI 결의 21호·1947 필리핀 기지협정 및 1945년 종전 시점 해외 미군기지 총수 집계 편차

## 1. 기본 정보
- **이슈 ID:** `ISSUE-539`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/14-territory.md`
- **관련 문서/파트:** `US_14-territory`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
UN TTPI 육지 1,779~1,854 km² vs 관리 해역 780만 km², 1945년 종전 시점 미 해외 군사기지 약 2,000~2,500개소(광의 30,000 시설 vs 주요 기지 400~500개소), 필리핀 영토 통계 포함/분리(967.5만 vs 937.5만 km²) 편차

## 3. 원인 분석 및 권장 검증 방법
UN 안보리 결의 제21호(S4), 1947 미·필리핀 군사기지협정 원문 및 Vine/Immerwahr(S5) 1차 시설 목록 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-539]
1. 대상 정본 문서: US_14-territory (united-states/14-territory.md)
2. 검증 주제: UN TTPI 결의 21호·1947 필리핀 기지협정 및 1945년 종전 시점 해외 미군기지 총수 집계 편차
3. 미해결/불일치 쟁점:
UN TTPI 육지 1,779~1,854 km² vs 관리 해역 780만 km², 1945년 종전 시점 미 해외 군사기지 약 2,000~2,500개소(광의 30,000 시설 vs 주요 기지 400~500개소), 필리핀 영토 통계 포함/분리(967.5만 vs 937.5만 km²) 편차
4. 권장 검증 방법 및 1차 사료:
UN 안보리 결의 제21호(S4), 1947 미·필리핀 군사기지협정 원문 및 Vine/Immerwahr(S5) 1차 시설 목록 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-539_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-539"
  target_doc: "US_14-territory"
  github_path: "united-states/14-territory.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
