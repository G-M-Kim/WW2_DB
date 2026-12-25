---
issue_id: "ISSUE-251"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "FR_15-resources"
github_path: "france/15-resources.md"
canonical_md_path: "content/track_b_countries/france/15-resources.md"
supplement_target_path: "content/supplements/track_b/ISSUE-251_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-251] 1940~1944년 로렌 철광석·조강 생산량(87개 주 vs 모젤 포함 90개 주) 및 독일 반출 알루미늄·철광석 비중 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-251`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/15-resources.md`
- **관련 문서/파트:** `FR_15-resources`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1943년 87개 주 행정통계(철광석 1,688만t·조강 513만t) vs 모젤 합산 90개 주 복원(철광석 2,700~2,800만t·조강 680~700만t); 1941~44 알루미늄 대독 반출 비중 50~60%(원괴 직접인도) vs 70~80%(알루미나·현지 독일발주 가공 포함)

## 3. 원인 분석 및 권장 검증 방법
1940-07 모젤 주 독일 관세권 사실상 합병에 따른 비시 SNS(87주) 대 독일 제국통계청 집계 단층 및 가공 반제품 포함 범위 차이. BA-MA·Archives nationales 1차 통계 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-251]
1. 대상 정본 문서: FR_15-resources (france/15-resources.md)
2. 검증 주제: 1940~1944년 로렌 철광석·조강 생산량(87개 주 vs 모젤 포함 90개 주) 및 독일 반출 알루미늄·철광석 비중 대조
3. 미해결/불일치 쟁점:
1943년 87개 주 행정통계(철광석 1,688만t·조강 513만t) vs 모젤 합산 90개 주 복원(철광석 2,700~2,800만t·조강 680~700만t); 1941~44 알루미늄 대독 반출 비중 50~60%(원괴 직접인도) vs 70~80%(알루미나·현지 독일발주 가공 포함)
4. 권장 검증 방법 및 1차 사료:
1940-07 모젤 주 독일 관세권 사실상 합병에 따른 비시 SNS(87주) 대 독일 제국통계청 집계 단층 및 가공 반제품 포함 범위 차이. BA-MA·Archives nationales 1차 통계 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-251_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-251"
  target_doc: "FR_15-resources"
  github_path: "france/15-resources.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
