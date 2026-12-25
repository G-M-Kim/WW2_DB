---
issue_id: "ISSUE-375"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_12-population"
github_path: "united-kingdom/12-population.md"
canonical_md_path: "content/track_b_countries/united-kingdom/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-375_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-375] 영국 정규군 전투사망(26.4만) vs 전체 군사사망(38.3만) 및 상선선원 사망자(3.0만 vs 3.6만) 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-375`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/12-population.md`
- **관련 문서/파트:** `GB_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1946 Cmd. 6832 전투사망(264,443명) vs CWGC 전체 군사사망(383,600~383,800명) 차액 내역 및 상선선원 순직자(30,248 vs 36,749명 — 라스카르·식민지 선원 포함 비중) 기준 차이

## 3. 원인 분석 및 권장 검증 방법
Cmd. 6832 백서(S5)·CSO(S1)·CWGC 최신 데이터베이스 원문 대조로 세부 군종·국적별 내역 검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-375]
1. 대상 정본 문서: GB_12-population (united-kingdom/12-population.md)
2. 검증 주제: 영국 정규군 전투사망(26.4만) vs 전체 군사사망(38.3만) 및 상선선원 사망자(3.0만 vs 3.6만) 대조
3. 미해결/불일치 쟁점:
1946 Cmd. 6832 전투사망(264,443명) vs CWGC 전체 군사사망(383,600~383,800명) 차액 내역 및 상선선원 순직자(30,248 vs 36,749명 — 라스카르·식민지 선원 포함 비중) 기준 차이
4. 권장 검증 방법 및 1차 사료:
Cmd. 6832 백서(S5)·CSO(S1)·CWGC 최신 데이터베이스 원문 대조로 세부 군종·국적별 내역 검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-375_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-375"
  target_doc: "GB_12-population"
  github_path: "united-kingdom/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
