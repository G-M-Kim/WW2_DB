---
issue_id: "ISSUE-123"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_15-resources"
github_path: "germany/15-resources.md"
canonical_md_path: "content/track_b_countries/germany/15-resources.md"
supplement_target_path: "content/supplements/track_b/ISSUE-123_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-123] 스웨덴 철광석·프랑스 로렌·헝가리 보크사이트·소련 니코폴 망간·핀란드 페차모 니켈 반출량 원문 검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-123`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/15-resources.md`
- **관련 문서/파트:** `DE_15-resources`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
대독일권 조강 생산(1943년 본토 3,060만t vs 점령지 포함 3,460만t), 천연고무 노획·봉쇄돌파선 반입량(45,000~65,000t 편차) 및 스웨덴 나르비크/룰레오 항구별 월간 선적량 1차 통계 미대조

## 3. 원인 분석 및 권장 검증 방법
MGFA Bd. 5/1·5/2(S4), Tooze(S5), Milward(S8) 및 스웨덴·독일 무역 원자료 직접 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-123]
1. 대상 정본 문서: DE_15-resources (germany/15-resources.md)
2. 검증 주제: 스웨덴 철광석·프랑스 로렌·헝가리 보크사이트·소련 니코폴 망간·핀란드 페차모 니켈 반출량 원문 검증
3. 미해결/불일치 쟁점:
대독일권 조강 생산(1943년 본토 3,060만t vs 점령지 포함 3,460만t), 천연고무 노획·봉쇄돌파선 반입량(45,000~65,000t 편차) 및 스웨덴 나르비크/룰레오 항구별 월간 선적량 1차 통계 미대조
4. 권장 검증 방법 및 1차 사료:
MGFA Bd. 5/1·5/2(S4), Tooze(S5), Milward(S8) 및 스웨덴·독일 무역 원자료 직접 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-123_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-123"
  target_doc: "DE_15-resources"
  github_path: "germany/15-resources.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
