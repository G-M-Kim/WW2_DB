---
issue_id: "ISSUE-574"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-21"
related_doc: "JP_01-tanks_part1"
github_path: "japan/01-tanks.md"
canonical_md_path: "content/track_b_countries/japan/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-574_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-574] 95식 하고·94식·97식 테케·2식 케토 생산량 및 파생형 포함 기준·전투 손실 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-574`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-21
- **원본 문서 경로:** `content/track_b_countries/japan/01-tanks.md`
- **관련 문서/파트:** `JP_01-tanks_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
95식 하고 2,300 vs 2,375대, 94식 823 vs 843대, 97식 테케 557 vs 593~616대, 2식 케토 29 vs 34대, 일본 전체 전차 1931~45 6,400~6,515대 vs 1940~45 4,500~4,800대 편차

## 3. 원인 분석 및 권장 검증 방법
화학·소독·관측 파생형 및 태국 수출분·개조차 집계 기준 차이 및 종전 시 문서 소각 공백; 노몬한·슬림강·사이판·슈무슈섬 기갑 손실 원문 통계 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-574]
1. 대상 정본 문서: JP_01-tanks_part1 (japan/01-tanks.md)
2. 검증 주제: 95식 하고·94식·97식 테케·2식 케토 생산량 및 파생형 포함 기준·전투 손실 대조
3. 미해결/불일치 쟁점:
95식 하고 2,300 vs 2,375대, 94식 823 vs 843대, 97식 테케 557 vs 593~616대, 2식 케토 29 vs 34대, 일본 전체 전차 1931~45 6,400~6,515대 vs 1940~45 4,500~4,800대 편차
4. 권장 검증 방법 및 1차 사료:
화학·소독·관측 파생형 및 태국 수출분·개조차 집계 기준 차이 및 종전 시 문서 소각 공백; 노몬한·슬림강·사이판·슈무슈섬 기갑 손실 원문 통계 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-574_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-574"
  target_doc: "JP_01-tanks_part1"
  github_path: "japan/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
