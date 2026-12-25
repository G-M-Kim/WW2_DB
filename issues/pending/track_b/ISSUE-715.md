---
issue_id: "ISSUE-715"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-23"
related_doc: "IT_01-tanks_part1"
github_path: "italy/01-tanks.md"
canonical_md_path: "content/track_b_countries/italy/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-715_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24"
---

# [ISSUE-715] IT_01-tanks_part1 핵심 1차·공식 전사(USSME) 및 학술서 원문 세부 페이지·ISBN 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-715`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-23
- **원본 문서 경로:** `content/track_b_countries/italy/01-tanks.md`
- **관련 문서/파트:** `IT_01-tanks_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
P1-S1(Pignato & Cappellano USSME Vol. 1~2), P1-S2(Cappellano & Battistelli Osprey NV 191), P1-S3(Riccio), P1-S8(USSME 동부전선 전사), P1-S9(Ceva & Curami USSME) 등 2차 인용·메타데이터 확인 상태

## 3. 원인 분석 및 권장 검증 방법
외부 아카이브·USSME 공식 전사·피아트-안살도 출고 대장 원문 직접 열람 후 세부 페이지·표 번호·ISBN 확정 및 열람 상태 갱신 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-715]
1. 대상 정본 문서: IT_01-tanks_part1 (italy/01-tanks.md)
2. 검증 주제: IT_01-tanks_part1 핵심 1차·공식 전사(USSME) 및 학술서 원문 세부 페이지·ISBN 대조
3. 미해결/불일치 쟁점:
P1-S1(Pignato & Cappellano USSME Vol. 1~2), P1-S2(Cappellano & Battistelli Osprey NV 191), P1-S3(Riccio), P1-S8(USSME 동부전선 전사), P1-S9(Ceva & Curami USSME) 등 2차 인용·메타데이터 확인 상태
4. 권장 검증 방법 및 1차 사료:
외부 아카이브·USSME 공식 전사·피아트-안살도 출고 대장 원문 직접 열람 후 세부 페이지·표 번호·ISBN 확정 및 열람 상태 갱신 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-715_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-715"
  target_doc: "IT_01-tanks_part1"
  github_path: "italy/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
