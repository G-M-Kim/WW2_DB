---
issue_id: "ISSUE-448"
track: "B"
status: "open"
raw_status: "open"
issue_type: "문서검증필요"
registered_date: "2026-12-20"
related_doc: "US_03-naval-vessels_part3"
github_path: "united-states/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/united-states/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-448_verified.md"
source_sheet: "document_only"
---

# [ISSUE-448] US_03-naval-vessels 검증 항목

## 1. 기본 정보
- **이슈 ID:** `ISSUE-448`
- **상태:** `open` (open)
- **유형:** 문서검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/03-naval-vessels.md`
- **관련 문서/파트:** `US_03-naval-vessels_part3`
- **동기화 출처 시트:** `document_only`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
- [ISSUE-448] 1947년 JANAC 공식 보고서(P3-S5), BuDocks 《Building the Navy's Bases in WWII》(NARA RG 71 — P3-S7), NHHC 《Project Hula》(P3-S8) 원문 대조를 통한 미 잠수함대 일본 상선·군함 격침 보정치(JANAC 1,113척 vs 현대 1,178척), 52척 상실 명부, ABSD 10척 인양 실적 및 대소 149척 실인도 내역 1차 검증 필요.

## 3. 원인 분석 및 권장 검증 방법
1차 사료 및 공식 아카이브 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-448]
1. 대상 정본 문서: US_03-naval-vessels_part3 (united-states/03-naval-vessels.md)
2. 검증 주제: US_03-naval-vessels 검증 항목
3. 미해결/불일치 쟁점:
- [ISSUE-448] 1947년 JANAC 공식 보고서(P3-S5), BuDocks 《Building the Navy's Bases in WWII》(NARA RG 71 — P3-S7), NHHC 《Project Hula》(P3-S8) 원문 대조를 통한 미 잠수함대 일본 상선·군함 격침 보정치(JANAC 1,113척 vs 현대 1,178척), 52척 상실 명부, ABSD 10척 인양 실적 및 대소 149척 실인도 내역 1차 검증 필요.
4. 권장 검증 방법 및 1차 사료:
1차 사료 및 공식 아카이브 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-448_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-448"
  target_doc: "US_03-naval-vessels_part3"
  github_path: "united-states/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
