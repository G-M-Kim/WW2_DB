---
issue_id: "ISSUE-108"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-16"
related_doc: "DE_12-population"
github_path: "germany/12-population.md"
canonical_md_path: "content/track_b_countries/germany/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-108_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-108] 독일 제국통계청 1933년(Bd. 451)·1939-05-17(Bd. 552) 공식 인구조사 원표 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-108`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/12-population.md`
- **관련 문서/파트:** `DE_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
구제국(6,931만)·대독일(7,938~7,953만)·보호령 포함(8,680~8,691만), 유대인 보충조사표(330,892명) 및 1차대전 출생 급감(1915~19년생) 연령 코호트 정밀 수치 원문 미열람(메타데이터 확인 기록)

## 3. 원인 분석 및 권장 검증 방법
Statistik des Deutschen Reichs Bd. 451/552 및 Statistisches Jahrbuch 원문 직접 열람 대조

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-108]
1. 대상 정본 문서: DE_12-population (germany/12-population.md)
2. 검증 주제: 독일 제국통계청 1933년(Bd. 451)·1939-05-17(Bd. 552) 공식 인구조사 원표 대조
3. 미해결/불일치 쟁점:
구제국(6,931만)·대독일(7,938~7,953만)·보호령 포함(8,680~8,691만), 유대인 보충조사표(330,892명) 및 1차대전 출생 급감(1915~19년생) 연령 코호트 정밀 수치 원문 미열람(메타데이터 확인 기록)
4. 권장 검증 방법 및 1차 사료:
Statistik des Deutschen Reichs Bd. 451/552 및 Statistisches Jahrbuch 원문 직접 열람 대조

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-108_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-108"
  target_doc: "DE_12-population"
  github_path: "germany/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
