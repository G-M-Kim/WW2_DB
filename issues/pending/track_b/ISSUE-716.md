---
issue_id: "ISSUE-716"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-23"
related_doc: "IT_01-tanks_part1"
github_path: "italy/01-tanks.md"
canonical_md_path: "content/track_b_countries/italy/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-716_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24"
---

# [ISSUE-716] L3 계열 총생산량·L6/40 순수 전차 대수·Fiat 3000 시칠리아 투입 수량·L3 cc 개조 대수 편차

## 1. 기본 정보
- **이슈 ID:** `ISSUE-716`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-23
- **원본 문서 경로:** `content/track_b_countries/italy/01-tanks.md`
- **관련 문서/파트:** `IT_01-tanks_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
L3 계열 총생산 2,000~2,200대(USSME 계보) vs 2,500대(구 영미권 문헌, 수출·CV 33 개수 중복 여부); L6/40 순수 전차 약 283대 vs 440~444대(파생형·독일 통제 생산 합산 차이); Fiat 3000 1940~43년 잔존/시칠리아 2개 중대 정확 대수; 동부전선 제67기갑대대 L6/40 55대 vs 60대; L3 cc 개조 10~20대 및 SPA 18D 68 vs 70 hp

## 3. 원인 분석 및 권장 검증 방법
USSME 공식 전사 및 피아트-안살도 공장 납품 대장·시칠리아/동부전선 전투상보 1차 사료 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-716]
1. 대상 정본 문서: IT_01-tanks_part1 (italy/01-tanks.md)
2. 검증 주제: L3 계열 총생산량·L6/40 순수 전차 대수·Fiat 3000 시칠리아 투입 수량·L3 cc 개조 대수 편차
3. 미해결/불일치 쟁점:
L3 계열 총생산 2,000~2,200대(USSME 계보) vs 2,500대(구 영미권 문헌, 수출·CV 33 개수 중복 여부); L6/40 순수 전차 약 283대 vs 440~444대(파생형·독일 통제 생산 합산 차이); Fiat 3000 1940~43년 잔존/시칠리아 2개 중대 정확 대수; 동부전선 제67기갑대대 L6/40 55대 vs 60대; L3 cc 개조 10~20대 및 SPA 18D 68 vs 70 hp
4. 권장 검증 방법 및 1차 사료:
USSME 공식 전사 및 피아트-안살도 공장 납품 대장·시칠리아/동부전선 전투상보 1차 사료 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-716_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-716"
  target_doc: "IT_01-tanks_part1"
  github_path: "italy/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
