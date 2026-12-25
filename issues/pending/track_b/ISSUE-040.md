---
issue_id: "ISSUE-040"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "검증 대기"
registered_date: "2026-12-16"
related_doc: "DE_04-aircraft_part1"
github_path: "germany/04-aircraft.md"
canonical_md_path: "content/track_b_countries/germany/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-040_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-040] Bf 109·Fw 190·Bf 110·Me 210 추축 동맹국·중립국 공여 및 면허생산 수량 교차검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-040`
- **상태:** `open` (미해결)
- **유형:** 검증 대기
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/04-aircraft.md`
- **관련 문서/파트:** `DE_04-aircraft_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
핀란드(Bf 109G 약 159대), 헝가리·루마니아·불가리아·이탈리아·크로아티아·슬로바키아·스위스·터키(Fw 190A-3a 72대)·스페인 인도·면허생산 대수의 1차 사료 교차검증 미완료

## 3. 원인 분석 및 권장 검증 방법
RLM 수출·동맹국 인도 장부 및 각국 공군 공식 사료 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-040]
1. 대상 정본 문서: DE_04-aircraft_part1 (germany/04-aircraft.md)
2. 검증 주제: Bf 109·Fw 190·Bf 110·Me 210 추축 동맹국·중립국 공여 및 면허생산 수량 교차검증
3. 미해결/불일치 쟁점:
핀란드(Bf 109G 약 159대), 헝가리·루마니아·불가리아·이탈리아·크로아티아·슬로바키아·스위스·터키(Fw 190A-3a 72대)·스페인 인도·면허생산 대수의 1차 사료 교차검증 미완료
4. 권장 검증 방법 및 1차 사료:
RLM 수출·동맹국 인도 장부 및 각국 공군 공식 사료 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-040_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-040"
  target_doc: "DE_04-aircraft_part1"
  github_path: "germany/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
