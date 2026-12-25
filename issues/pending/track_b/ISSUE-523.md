---
issue_id: "ISSUE-523"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-20"
related_doc: "US_11-military-industry_part1"
github_path: "united-states/11-military-industry.md"
canonical_md_path: "content/track_b_countries/united-states/11-military-industry.md"
supplement_target_path: "content/supplements/track_b/ISSUE-523_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-523] WPB 100대 군수계약 순위 기준일·포드 윌로우 런 완제품/키트·DPC/연방 설비투자 총액 편차

## 1. 기본 정보
- **이슈 ID:** `ISSUE-523`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/11-military-industry.md`
- **관련 문서/파트:** `US_11-military-industry_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
WPB 상위 계약 1940-06~1944-09(GM 138억·Curtiss-Wright 71억·Ford 52.7억 달러) vs 1945-08 최종 정산, 포드 윌로우 런 B-24 8,685기(완제품 6,792 + 키트 1,893기), DPC 단독 70억~90억 달러 vs 연방정부 전체 군수 설비투자 170억~175억 달러

## 3. 원인 분석 및 권장 검증 방법
1945년 미 상원 중소기업위 WPB 100대 계약 원표(P1-S1), RFC/DPC 최종 보고서(P1-S2, S3) 및 USAAF Statistical Digest(P1-S4) 직접 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-523]
1. 대상 정본 문서: US_11-military-industry_part1 (united-states/11-military-industry.md)
2. 검증 주제: WPB 100대 군수계약 순위 기준일·포드 윌로우 런 완제품/키트·DPC/연방 설비투자 총액 편차
3. 미해결/불일치 쟁점:
WPB 상위 계약 1940-06~1944-09(GM 138억·Curtiss-Wright 71억·Ford 52.7억 달러) vs 1945-08 최종 정산, 포드 윌로우 런 B-24 8,685기(완제품 6,792 + 키트 1,893기), DPC 단독 70억~90억 달러 vs 연방정부 전체 군수 설비투자 170억~175억 달러
4. 권장 검증 방법 및 1차 사료:
1945년 미 상원 중소기업위 WPB 100대 계약 원표(P1-S1), RFC/DPC 최종 보고서(P1-S2, S3) 및 USAAF Statistical Digest(P1-S4) 직접 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-523_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-523"
  target_doc: "US_11-military-industry_part1"
  github_path: "united-states/11-military-industry.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
