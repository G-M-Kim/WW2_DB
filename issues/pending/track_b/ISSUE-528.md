---
issue_id: "ISSUE-528"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-20"
related_doc: "US_12-population"
github_path: "united-states/12-population.md"
canonical_md_path: "content/track_b_countries/united-states/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-528_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-528] 1940년 제16차 인구조사 및 1939~1946년 연도별 인구·출생률·주별 순이동 원표 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-528`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/12-population.md`
- **관련 문서/파트:** `US_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
본토 48주 131,669,275명, 알래스카 72,524·하와이 423,330·필리핀 1,635.6만·푸에르토리코 186.9만, 1939~46년 총인구(+905만 순증)·상주인구 괴리(745만)·출생률(18.8→22.7→24.1‰) 및 캘리포니아 순이동(691만→934만)을 메타데이터 확인 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
16th Census of the United States: 1940(Vol. I–IV) 및 Historical Statistics of the United States(S1) 원문 표 직접 열람으로 페이지·표 번호 확정 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-528]
1. 대상 정본 문서: US_12-population (united-states/12-population.md)
2. 검증 주제: 1940년 제16차 인구조사 및 1939~1946년 연도별 인구·출생률·주별 순이동 원표 대조
3. 미해결/불일치 쟁점:
본토 48주 131,669,275명, 알래스카 72,524·하와이 423,330·필리핀 1,635.6만·푸에르토리코 186.9만, 1939~46년 총인구(+905만 순증)·상주인구 괴리(745만)·출생률(18.8→22.7→24.1‰) 및 캘리포니아 순이동(691만→934만)을 메타데이터 확인 상태로 수록
4. 권장 검증 방법 및 1차 사료:
16th Census of the United States: 1940(Vol. I–IV) 및 Historical Statistics of the United States(S1) 원문 표 직접 열람으로 페이지·표 번호 확정 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-528_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-528"
  target_doc: "US_12-population"
  github_path: "united-states/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
