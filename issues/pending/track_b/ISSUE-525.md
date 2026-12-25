---
issue_id: "ISSUE-525"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-20"
related_doc: "US_11-military-industry_part2"
github_path: "united-states/11-military-industry.md"
canonical_md_path: "content/track_b_countries/united-states/11-military-industry.md"
supplement_target_path: "content/supplements/track_b/ISSUE-525_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-525] Part 2 철강·알루미늄·국영 조병창·소화기·광학 4개 군 전시 통계 1차 원문 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-525`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/11-military-industry.md`
- **관련 문서/파트:** `US_11-military-industry_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
조강 8,964만 쇼트톤, 알루미늄 92만 톤, 스프링필드 M1 개런드 353만 정, 레밍턴 탄약 160억 발+, M1 카빈 611만 정 공장별 분담(IBM·Rock-Ola·Underwood 등), 노르덴 조준기 7.2만~9만 대 수치를 메타데이터 확인 및 2차 인용 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
CMH Green Book The Ordnance Department(P2-S4) 및 CPA WPB 공식사(P2-S1) 원문 표 직접 확인 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-525]
1. 대상 정본 문서: US_11-military-industry_part2 (united-states/11-military-industry.md)
2. 검증 주제: Part 2 철강·알루미늄·국영 조병창·소화기·광학 4개 군 전시 통계 1차 원문 대조
3. 미해결/불일치 쟁점:
조강 8,964만 쇼트톤, 알루미늄 92만 톤, 스프링필드 M1 개런드 353만 정, 레밍턴 탄약 160억 발+, M1 카빈 611만 정 공장별 분담(IBM·Rock-Ola·Underwood 등), 노르덴 조준기 7.2만~9만 대 수치를 메타데이터 확인 및 2차 인용 상태로 수록
4. 권장 검증 방법 및 1차 사료:
CMH Green Book The Ordnance Department(P2-S4) 및 CPA WPB 공식사(P2-S1) 원문 표 직접 확인 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-525_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-525"
  target_doc: "US_11-military-industry_part2"
  github_path: "united-states/11-military-industry.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
