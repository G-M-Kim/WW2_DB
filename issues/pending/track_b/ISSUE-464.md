---
issue_id: "ISSUE-464"
track: "B"
status: "open"
raw_status: "open"
issue_type: "문서검증필요"
registered_date: "2026-12-20"
related_doc: "US_04-aircraft_part4"
github_path: "united-states/04-aircraft.md"
canonical_md_path: "content/track_b_countries/united-states/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-464_verified.md"
source_sheet: "document_only"
---

# [ISSUE-464] US_04-aircraft 검증 항목

## 1. 기본 정보
- **이슈 ID:** `ISSUE-464`
- **상태:** `open` (open)
- **유형:** 문서검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/04-aircraft.md`
- **관련 문서/파트:** `US_04-aircraft_part4`
- **동기화 출처 시트:** `document_only`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
- [ISSUE-464] 《Army Air Forces Statistical Digest (1945-12)》(P4-S4), WPB 최종 보고서(NARA RG 179 — P4-S6), 랜드리스 국별 인도표(NARA RG 18/169 — P4-S7) 원문 대조를 통한 미국 총생산량(1940-07~1945-08 295,959~296,429기 vs 1940~45 303,713기), 1944년 정점(96,318기), 기체 중량 비교 및 대영·대소(14,795 발송 vs 14,018~14,126 실수령) 랜드리스 회계 수치의 1차 검증 필요.

## 3. 원인 분석 및 권장 검증 방법
1차 사료 및 공식 아카이브 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-464]
1. 대상 정본 문서: US_04-aircraft_part4 (united-states/04-aircraft.md)
2. 검증 주제: US_04-aircraft 검증 항목
3. 미해결/불일치 쟁점:
- [ISSUE-464] 《Army Air Forces Statistical Digest (1945-12)》(P4-S4), WPB 최종 보고서(NARA RG 179 — P4-S6), 랜드리스 국별 인도표(NARA RG 18/169 — P4-S7) 원문 대조를 통한 미국 총생산량(1940-07~1945-08 295,959~296,429기 vs 1940~45 303,713기), 1944년 정점(96,318기), 기체 중량 비교 및 대영·대소(14,795 발송 vs 14,018~14,126 실수령) 랜드리스 회계 수치의 1차 검증 필요.
4. 권장 검증 방법 및 1차 사료:
1차 사료 및 공식 아카이브 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-464_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-464"
  target_doc: "US_04-aircraft_part4"
  github_path: "united-states/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
