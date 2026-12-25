---
issue_id: "ISSUE-531"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-20"
related_doc: "US_12-population"
github_path: "united-states/12-population.md"
canonical_md_path: "content/track_b_countries/united-states/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-531_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-531] 미 상선단 사망자·제2차 흑인 대이주·필리핀 연방 희생자·총사망 집계 범위 교차검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-531`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/12-population.md`
- **관련 문서/파트:** `US_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
미 상선단 사망 초기 5,662~6,000명 vs 현대 보정 8,400~9,521명(3.9%), 미국 총사망 405,399 vs 418,500명, 1940~45년 제2차 흑인 대이주 순이동 70만~100만 명, 당시 자치령 필리핀 연방 희생자 50만~100만 명

## 3. 원인 분석 및 권장 검증 방법
MARAD/해안경비대 상선단 기록(S6), National WWII Museum, Census 1940/1950 인구이동 원표 직접 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-531]
1. 대상 정본 문서: US_12-population (united-states/12-population.md)
2. 검증 주제: 미 상선단 사망자·제2차 흑인 대이주·필리핀 연방 희생자·총사망 집계 범위 교차검증
3. 미해결/불일치 쟁점:
미 상선단 사망 초기 5,662~6,000명 vs 현대 보정 8,400~9,521명(3.9%), 미국 총사망 405,399 vs 418,500명, 1940~45년 제2차 흑인 대이주 순이동 70만~100만 명, 당시 자치령 필리핀 연방 희생자 50만~100만 명
4. 권장 검증 방법 및 1차 사료:
MARAD/해안경비대 상선단 기록(S6), National WWII Museum, Census 1940/1950 인구이동 원표 직접 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-531_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-531"
  target_doc: "US_12-population"
  github_path: "united-states/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
