---
issue_id: "ISSUE-145"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-17"
related_doc: "DE_21-naval-doctrine"
github_path: "germany/21-naval-doctrine.md"
canonical_md_path: "content/track_b_countries/germany/21-naval-doctrine.md"
supplement_target_path: "content/supplements/track_b/ISSUE-145_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-145] 대서양 전투 연합국 상선 격침 총량(1,350만~1,468만 GRT), U-Boot 손실(757~785척) 및 한니발 작전 철수 인원(180만~250만 명) 편차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-145`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-17
- **원본 문서 경로:** `content/track_b_countries/germany/21-naval-doctrine.md`
- **관련 문서/파트:** `DE_21-naval-doctrine`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Rohwer·Blair(S5·S6) 2,750~2,828척(1,420만~1,468만 GRT) vs Roskill(S8) 2,603~2,779척(1,350만~1,450만 GRT); U-Boot 손실 757~785척(승조원 전사 70~75%); 한니발 작전 철수 180만~220만 vs 250만 명 편차 확인

## 3. 원인 분석 및 권장 검증 방법
Rohwer(S6)·Roskill(S8)·Blair(S5)·MGFA(S2) 연도별·해역별 1차 통계표 원문 대조로 중립국·기뢰·자침·비공식 탑승 집계 기준 정밀 검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-145]
1. 대상 정본 문서: DE_21-naval-doctrine (germany/21-naval-doctrine.md)
2. 검증 주제: 대서양 전투 연합국 상선 격침 총량(1,350만~1,468만 GRT), U-Boot 손실(757~785척) 및 한니발 작전 철수 인원(180만~250만 명) 편차 대조
3. 미해결/불일치 쟁점:
Rohwer·Blair(S5·S6) 2,750~2,828척(1,420만~1,468만 GRT) vs Roskill(S8) 2,603~2,779척(1,350만~1,450만 GRT); U-Boot 손실 757~785척(승조원 전사 70~75%); 한니발 작전 철수 180만~220만 vs 250만 명 편차 확인
4. 권장 검증 방법 및 1차 사료:
Rohwer(S6)·Roskill(S8)·Blair(S5)·MGFA(S2) 연도별·해역별 1차 통계표 원문 대조로 중립국·기뢰·자침·비공식 탑승 집계 기준 정밀 검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-145_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-145"
  target_doc: "DE_21-naval-doctrine"
  github_path: "germany/21-naval-doctrine.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
