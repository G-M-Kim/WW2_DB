---
issue_id: "ISSUE-530"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-20"
related_doc: "US_12-population"
github_path: "united-states/12-population.md"
canonical_md_path: "content/track_b_countries/united-states/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-530_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-530] CRS RL32492 및 육군부 AGO 1953 보고서 군종별 사상자·포로 사망률 원표 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-530`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/12-population.md`
- **관련 문서/파트:** `US_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
정규군 누적 16,112,566명, 총사망 405,399명(전투 291,557 + 비전투 113,842), 부상 670,846명, 해안경비대 1,917명 합산/분리 기준, USAAF 약 8.8만 사망 및 유럽(1.1%) vs 태평양(33~40%) 미군 포로 사망률 수치를 메타데이터 확인 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
CRS Report RL32492 및 War Department AGO 1953 공식 보고서(S5) 원문 표 직접 확인 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-530]
1. 대상 정본 문서: US_12-population (united-states/12-population.md)
2. 검증 주제: CRS RL32492 및 육군부 AGO 1953 보고서 군종별 사상자·포로 사망률 원표 대조
3. 미해결/불일치 쟁점:
정규군 누적 16,112,566명, 총사망 405,399명(전투 291,557 + 비전투 113,842), 부상 670,846명, 해안경비대 1,917명 합산/분리 기준, USAAF 약 8.8만 사망 및 유럽(1.1%) vs 태평양(33~40%) 미군 포로 사망률 수치를 메타데이터 확인 상태로 수록
4. 권장 검증 방법 및 1차 사료:
CRS Report RL32492 및 War Department AGO 1953 공식 보고서(S5) 원문 표 직접 확인 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-530_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-530"
  target_doc: "US_12-population"
  github_path: "united-states/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
