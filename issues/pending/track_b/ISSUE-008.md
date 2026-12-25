---
issue_id: "ISSUE-008"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_01-tanks"
github_path: "germany/01-tanks.md"
canonical_md_path: "content/track_b_countries/germany/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-008_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-008] 중전차군(Tiger I·II) 및 돌격포·돌격전차 생산량·포탑 명칭·장갑 취성 검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-008`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/01-tanks.md`
- **관련 문서/파트:** `DE_01-tanks`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Tiger I 1,347~1,355대, Tiger II 489~492대(크루프 초기형 포탑 50기), StuG III 9,200~9,400대(Ausf. G 7,720~7,893대), StuH 42 1,211~1,299대, StuG IV 1,108~1,141대, Sturmtiger 18~19대

## 3. 원인 분석 및 권장 검증 방법
시제·지휘전차·구형 차대 개조(Umbau) 합산 기준 및 1945년 말기 기록 유실 차이. BA-MA Wa Prüf 6 월별 인수표, Panzer Tracts No. 6·8·23 및 쿠빈카 보고서 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-008]
1. 대상 정본 문서: DE_01-tanks (germany/01-tanks.md)
2. 검증 주제: 중전차군(Tiger I·II) 및 돌격포·돌격전차 생산량·포탑 명칭·장갑 취성 검증
3. 미해결/불일치 쟁점:
Tiger I 1,347~1,355대, Tiger II 489~492대(크루프 초기형 포탑 50기), StuG III 9,200~9,400대(Ausf. G 7,720~7,893대), StuH 42 1,211~1,299대, StuG IV 1,108~1,141대, Sturmtiger 18~19대
4. 권장 검증 방법 및 1차 사료:
시제·지휘전차·구형 차대 개조(Umbau) 합산 기준 및 1945년 말기 기록 유실 차이. BA-MA Wa Prüf 6 월별 인수표, Panzer Tracts No. 6·8·23 및 쿠빈카 보고서 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-008_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-008"
  target_doc: "DE_01-tanks"
  github_path: "germany/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
