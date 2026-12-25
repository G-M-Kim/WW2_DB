---
issue_id: "ISSUE-374"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-19"
related_doc: "GB_12-population"
github_path: "united-kingdom/12-population.md"
canonical_md_path: "content/track_b_countries/united-kingdom/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-374_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-374] 1939~1946 본토 총인구(해외파병군 포함 vs 민간인) 및 1939 국가등록 1차 원문 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-374`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/12-population.md`
- **관련 문서/파트:** `GB_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1939-06 본토 총인구(4,776.2만)→1945-06(4,918.2만, +142만 순증) 시계열과 1939-09-29 국가등록(민간인 ~4,650만+) 수치를 2차 인용 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
CSO Statistical Digest(S1)·GRO 연보(S2) 및 TNA Kew RG 101(1939 Register, S8) 원문 직접 열람 대조 후 열람 상태 갱신

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-374]
1. 대상 정본 문서: GB_12-population (united-kingdom/12-population.md)
2. 검증 주제: 1939~1946 본토 총인구(해외파병군 포함 vs 민간인) 및 1939 국가등록 1차 원문 대조
3. 미해결/불일치 쟁점:
1939-06 본토 총인구(4,776.2만)→1945-06(4,918.2만, +142만 순증) 시계열과 1939-09-29 국가등록(민간인 ~4,650만+) 수치를 2차 인용 상태로 수록
4. 권장 검증 방법 및 1차 사료:
CSO Statistical Digest(S1)·GRO 연보(S2) 및 TNA Kew RG 101(1939 Register, S8) 원문 직접 열람 대조 후 열람 상태 갱신

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-374_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-374"
  target_doc: "GB_12-population"
  github_path: "united-kingdom/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
