---
issue_id: "ISSUE-578"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-21"
related_doc: "JP_01-tanks_part2"
github_path: "japan/01-tanks.md"
canonical_md_path: "content/track_b_countries/japan/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-578_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-578] 89식 갑/을 비중·97식 개조분·3식 치누/치누 개·특2/3식 내화정 생산량 및 47mm 관통력·루손 손실 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-578`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-21
- **원본 문서 경로:** `content/track_b_countries/japan/01-tanks.md`
- **관련 문서/파트:** `JP_01-tanks_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
89식 총 404대 내 갑220/을184 vs 갑113/을291, 97식 신포탑 신규 930대+구포탑 개조 약 300대 합산 기준, 3식 치누 144 vs 166대, 치누 개 실차 여부, 특2식 카미 180~184대·특3식 카치 12 vs 19대, 47mm 관통력(55~70mm) 편차

## 3. 원인 분석 및 권장 검증 방법
전환기 개장차·구포탑 개조물량·종전 직전 미완성 차체·해군 발주/출하 기준 차이 및 시험 강판 경도·입사각 차이; 루손 산마누엘·무뇨스 제2전차사단 손실 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-578]
1. 대상 정본 문서: JP_01-tanks_part2 (japan/01-tanks.md)
2. 검증 주제: 89식 갑/을 비중·97식 개조분·3식 치누/치누 개·특2/3식 내화정 생산량 및 47mm 관통력·루손 손실 대조
3. 미해결/불일치 쟁점:
89식 총 404대 내 갑220/을184 vs 갑113/을291, 97식 신포탑 신규 930대+구포탑 개조 약 300대 합산 기준, 3식 치누 144 vs 166대, 치누 개 실차 여부, 특2식 카미 180~184대·특3식 카치 12 vs 19대, 47mm 관통력(55~70mm) 편차
4. 권장 검증 방법 및 1차 사료:
전환기 개장차·구포탑 개조물량·종전 직전 미완성 차체·해군 발주/출하 기준 차이 및 시험 강판 경도·입사각 차이; 루손 산마누엘·무뇨스 제2전차사단 손실 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-578_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-578"
  target_doc: "JP_01-tanks_part2"
  github_path: "japan/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
