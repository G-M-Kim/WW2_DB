---
issue_id: "ISSUE-006"
track: "B"
status: "hold"
raw_status: "보류(사람/오프라인 검토 필요)"
issue_type: "검증 대기"
registered_date: "2026-12-15"
related_doc: "DE_01-tanks"
github_path: "germany/01-tanks.md"
canonical_md_path: "content/track_b_countries/germany/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-006_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-006] 중형전차군(Phase 2-2) 아카이브 사진 식별자 미확인

## 1. 기본 정보
- **이슈 ID:** `ISSUE-006`
- **상태:** `hold` (보류(사람/오프라인 검토 필요))
- **유형:** 검증 대기
- **등록일:** 2026-12-15
- **원본 문서 경로:** `content/track_b_countries/germany/01-tanks.md`
- **관련 문서/파트:** `DE_01-tanks`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Phase 2-2 수록 중형전차 17개 항목의 Bundesarchiv(BArch Bild) 공식 카탈로그 ID 미기재

## 3. 원인 분석 및 권장 검증 방법
원문 아카이브 미열람 원칙 준수로 임의 기재 배제. Bundesarchiv 디지털 아카이브 원문 카탈로그 조회 후 보완 필요 | [2026-12-21 1차 보완조사] Bundesarchiv Digitales Bildarchiv(S25, Bild 101I·Bild 183) 조회 대상 범위에 Phase 2-2 중형전차 17개 항목 정본 반영 완료. 날조 방지 원칙상 미검증 Bild ID 임의 기재 배제; 실제 디지털 아카이브 카탈로그 직접 검색·17개 항목 기입은 사람/오프라인 검토 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-006]
1. 대상 정본 문서: DE_01-tanks (germany/01-tanks.md)
2. 검증 주제: 중형전차군(Phase 2-2) 아카이브 사진 식별자 미확인
3. 미해결/불일치 쟁점:
Phase 2-2 수록 중형전차 17개 항목의 Bundesarchiv(BArch Bild) 공식 카탈로그 ID 미기재
4. 권장 검증 방법 및 1차 사료:
원문 아카이브 미열람 원칙 준수로 임의 기재 배제. Bundesarchiv 디지털 아카이브 원문 카탈로그 조회 후 보완 필요 | [2026-12-21 1차 보완조사] Bundesarchiv Digitales Bildarchiv(S25, Bild 101I·Bild 183) 조회 대상 범위에 Phase 2-2 중형전차 17개 항목 정본 반영 완료. 날조 방지 원칙상 미검증 Bild ID 임의 기재 배제; 실제 디지털 아카이브 카탈로그 직접 검색·17개 항목 기입은 사람/오프라인 검토 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-006_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-006"
  target_doc: "DE_01-tanks"
  github_path: "germany/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
