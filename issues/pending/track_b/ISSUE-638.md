---
issue_id: "ISSUE-638"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-22"
related_doc: "JP_07-combat-personnel_part1"
github_path: "japan/07-combat-personnel.md"
canonical_md_path: "content/track_b_countries/japan/07-combat-personnel.md"
supplement_target_path: "content/supplements/track_b/ISSUE-638_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24"
---

# [ISSUE-638] Part 1 주요 전역·전쟁범죄(난징·싱가포르 숙청·임팔·마닐라·오키나와) 희생·손실 수치 편차 검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-638`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-22
- **원본 문서 경로:** `content/track_b_countries/japan/07-combat-personnel.md`
- **관련 문서/파트:** `JP_07-combat-personnel_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
난징 4만~20만 vs 30만; 싱가포르 숙청 5천~6천 vs 2.5만~5만+; 임팔 손실 3만 vs 5.3만~6.5만+; 오키나와 민간인 9.4만~12만 vs 14.9만(평화의 초석)

## 3. 원인 분석 및 권장 검증 방법
집계 시점·지리 범위·항복 포로 및 군속/방위대 포함 기준 차이; 1차 전범재판 속기록 및 전사총서 원표 직접 교차 검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-638]
1. 대상 정본 문서: JP_07-combat-personnel_part1 (japan/07-combat-personnel.md)
2. 검증 주제: Part 1 주요 전역·전쟁범죄(난징·싱가포르 숙청·임팔·마닐라·오키나와) 희생·손실 수치 편차 검증
3. 미해결/불일치 쟁점:
난징 4만~20만 vs 30만; 싱가포르 숙청 5천~6천 vs 2.5만~5만+; 임팔 손실 3만 vs 5.3만~6.5만+; 오키나와 민간인 9.4만~12만 vs 14.9만(평화의 초석)
4. 권장 검증 방법 및 1차 사료:
집계 시점·지리 범위·항복 포로 및 군속/방위대 포함 기준 차이; 1차 전범재판 속기록 및 전사총서 원표 직접 교차 검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-638_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-638"
  target_doc: "JP_07-combat-personnel_part1"
  github_path: "japan/07-combat-personnel.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
