---
issue_id: "ISSUE-152"
track: "B"
status: "open"
raw_status: "open"
issue_type: "문서검증필요"
registered_date: "2026-12-17"
related_doc: "FR_01-tanks_part1"
github_path: "france/01-tanks.md"
canonical_md_path: "content/track_b_countries/france/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-152_verified.md"
source_sheet: "document_only"
---

# [ISSUE-152] FR_01-tanks 검증 항목

## 1. 기본 정보
- **이슈 ID:** `ISSUE-152`
- **상태:** `open` (open)
- **유형:** 문서검증필요
- **등록일:** 2026-12-17
- **원본 문서 경로:** `content/track_b_countries/france/01-tanks.md`
- **관련 문서/파트:** `FR_01-tanks_part1`
- **동기화 출처 시트:** `document_only`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
- [ISSUE-152] 프랑스 국방역사처(SHD Vincennes, P1-S6) 및 Vauvillier(P1-S1)·Danjou(P1-S2) 원문 직접 열람을 통한 R35/R40, H35/H39(37mm SA 38 탑재 정확 수량), SOMUA S35(427 vs 440대), AMC 35(47 vs 57대)의 월별 인수 장부 및 1940-05-10 정확한 실배치 수량 1차 대조 필요.

## 3. 원인 분석 및 권장 검증 방법
1차 사료 및 공식 아카이브 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-152]
1. 대상 정본 문서: FR_01-tanks_part1 (france/01-tanks.md)
2. 검증 주제: FR_01-tanks 검증 항목
3. 미해결/불일치 쟁점:
- [ISSUE-152] 프랑스 국방역사처(SHD Vincennes, P1-S6) 및 Vauvillier(P1-S1)·Danjou(P1-S2) 원문 직접 열람을 통한 R35/R40, H35/H39(37mm SA 38 탑재 정확 수량), SOMUA S35(427 vs 440대), AMC 35(47 vs 57대)의 월별 인수 장부 및 1940-05-10 정확한 실배치 수량 1차 대조 필요.
4. 권장 검증 방법 및 1차 사료:
1차 사료 및 공식 아카이브 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-152_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-152"
  target_doc: "FR_01-tanks_part1"
  github_path: "france/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
