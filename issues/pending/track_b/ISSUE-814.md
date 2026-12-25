---
issue_id: "ISSUE-814"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-25"
related_doc: "IT_12-population"
github_path: "italy/12-population.md"
canonical_md_path: "content/track_b_countries/italy/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-814_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-814] 이탈리아군 누적 동원, 연합군/소련 포로, 독일 IMI 군사억류자(60만~65만) 및 대독 노동자 통계 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-814`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-25
- **원본 문서 경로:** `content/track_b_countries/italy/12-population.md`
- **관련 문서/파트:** `IT_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1940~1945년 이탈리아군 누적 동원 인원(400만~450만), 연합군 포로(60만~65만)·소련 ARMIR 포로(6만~7만 중 생환 ~1만)·독일 IMI 군사억류자(무장해제 80만~100만 vs 독일 이송 60만~65만, 사망 4만~5만) 및 대독 계약/강제노동자(30만~50만 + 10만~15만) 수치 편차 대조

## 3. 원인 분석 및 권장 검증 방법
USSME(S3)·Schreiber·Hammermann(S6) 1차 원표 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-814]
1. 대상 정본 문서: IT_12-population (italy/12-population.md)
2. 검증 주제: 이탈리아군 누적 동원, 연합군/소련 포로, 독일 IMI 군사억류자(60만~65만) 및 대독 노동자 통계 대조
3. 미해결/불일치 쟁점:
1940~1945년 이탈리아군 누적 동원 인원(400만~450만), 연합군 포로(60만~65만)·소련 ARMIR 포로(6만~7만 중 생환 ~1만)·독일 IMI 군사억류자(무장해제 80만~100만 vs 독일 이송 60만~65만, 사망 4만~5만) 및 대독 계약/강제노동자(30만~50만 + 10만~15만) 수치 편차 대조
4. 권장 검증 방법 및 1차 사료:
USSME(S3)·Schreiber·Hammermann(S6) 1차 원표 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-814_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-814"
  target_doc: "IT_12-population"
  github_path: "italy/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
