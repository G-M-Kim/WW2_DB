---
issue_id: "ISSUE-095"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "검증 대기"
registered_date: "2026-12-16"
related_doc: "DE_09-scientific-personnel_part1"
github_path: "germany/09-scientific-personnel.md"
canonical_md_path: "content/track_b_countries/germany/09-scientific-personnel.md"
supplement_target_path: "content/supplements/track_b/ISSUE-095_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-095] Part 1 메타데이터 블록 연결 파트 목록 및 문서 상태 후속 동기화 검토

## 1. 기본 정보
- **이슈 ID:** `ISSUE-095`
- **상태:** `open` (미해결)
- **유형:** 검증 대기
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/09-scientific-personnel.md`
- **관련 문서/파트:** `DE_09-scientific-personnel_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
DE_09-scientific-personnel_part2 완결 완료. 기존 Part 1 본문 무손실 보존 원칙에 따라 Master Control에서 Part 1~2 통합 링크 관리 중이며 Part 1 상단 메타데이터 연결 링크 동기화 여부 확인 필요

## 3. 원인 분석 및 권장 검증 방법
GitHub 병합·백업 시 또는 별도 정비 사이클에서 Part 1 상단 메타데이터에 Part 2 확정 URL 반영 검토

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-095]
1. 대상 정본 문서: DE_09-scientific-personnel_part1 (germany/09-scientific-personnel.md)
2. 검증 주제: Part 1 메타데이터 블록 연결 파트 목록 및 문서 상태 후속 동기화 검토
3. 미해결/불일치 쟁점:
DE_09-scientific-personnel_part2 완결 완료. 기존 Part 1 본문 무손실 보존 원칙에 따라 Master Control에서 Part 1~2 통합 링크 관리 중이며 Part 1 상단 메타데이터 연결 링크 동기화 여부 확인 필요
4. 권장 검증 방법 및 1차 사료:
GitHub 병합·백업 시 또는 별도 정비 사이클에서 Part 1 상단 메타데이터에 Part 2 확정 URL 반영 검토

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-095_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-095"
  target_doc: "DE_09-scientific-personnel_part1"
  github_path: "germany/09-scientific-personnel.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
