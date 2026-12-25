---
issue_id: "ISSUE-283"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_01-tanks_part1"
github_path: "united-kingdom/01-tanks.md"
canonical_md_path: "content/track_b_countries/united-kingdom/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-283_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-283] 영국 경전차(Mk VI·Tetrarch)·순항전차(A13·Cromwell/Centaur·Comet) 세부 생산 대수 편차 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-283`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/01-tanks.md`
- **관련 문서/파트:** `GB_01-tanks_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Light Tank Mk VI(1,300~1,500 vs 1,682대), Tetrarch(100 vs 177대), A13 Mk III/IV(665 vs 720~730대), Cromwell 단독 3,066+Centaur 950 vs 통합 4,016대, Comet 총 1,186대 중 1945-05 VE-Day 이전 완성량(300~450대) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
AA 개조·인도 발주분 합산 기준, A27 통합/엔진별 분리 집계, 1945-05 이후 평시 계약분 포함 여부 차이. TNA Kew(WO 194/SUPP 14)·Postan(P1-S3)·Coombs(P1-S4) 원문 대장 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-283]
1. 대상 정본 문서: GB_01-tanks_part1 (united-kingdom/01-tanks.md)
2. 검증 주제: 영국 경전차(Mk VI·Tetrarch)·순항전차(A13·Cromwell/Centaur·Comet) 세부 생산 대수 편차 1차 대조
3. 미해결/불일치 쟁점:
Light Tank Mk VI(1,300~1,500 vs 1,682대), Tetrarch(100 vs 177대), A13 Mk III/IV(665 vs 720~730대), Cromwell 단독 3,066+Centaur 950 vs 통합 4,016대, Comet 총 1,186대 중 1945-05 VE-Day 이전 완성량(300~450대) 편차 확인
4. 권장 검증 방법 및 1차 사료:
AA 개조·인도 발주분 합산 기준, A27 통합/엔진별 분리 집계, 1945-05 이후 평시 계약분 포함 여부 차이. TNA Kew(WO 194/SUPP 14)·Postan(P1-S3)·Coombs(P1-S4) 원문 대장 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-283_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-283"
  target_doc: "GB_01-tanks_part1"
  github_path: "united-kingdom/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
