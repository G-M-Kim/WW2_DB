---
issue_id: "ISSUE-617"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-21"
related_doc: "JP_05-infantry-equipment_part1"
github_path: "japan/05-infantry-equipment.md"
canonical_md_path: "content/track_b_countries/japan/05-infantry-equipment.md"
supplement_target_path: "content/supplements/track_b/ISSUE-617_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24"
---

# [ISSUE-617] 38식·99식 소총, 100식 기관단총, 14년식·94식 권총, 해군 베식 및 4식 자동소총 생산량 편차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-617`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-21
- **원본 문서 경로:** `content/track_b_countries/japan/05-infantry-equipment.md`
- **관련 문서/파트:** `JP_05-infantry-equipment_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
38식(300~340만 정)·99식(350~380만 정), 100식 기관단총(일련번호 분석 10,000~11,500정 vs 구 문헌 24,000~27,000정), 14년식(27.9~28.2만 정)·94식(7.0~7.2만 정)·베식(3,000~6,000정), 4식 자동소총 시제(완성 100~125정 vs 부품 포함 250정) 편차

## 3. 원인 분석 및 권장 검증 방법
조병창 일련번호 블록 건너뛰기(100식), 1945년 공습·해외 조병창 원장 소실, 기병총/수출분/미인도분 산입 기준 차이 1차 조병창 원장 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-617]
1. 대상 정본 문서: JP_05-infantry-equipment_part1 (japan/05-infantry-equipment.md)
2. 검증 주제: 38식·99식 소총, 100식 기관단총, 14년식·94식 권총, 해군 베식 및 4식 자동소총 생산량 편차 대조
3. 미해결/불일치 쟁점:
38식(300~340만 정)·99식(350~380만 정), 100식 기관단총(일련번호 분석 10,000~11,500정 vs 구 문헌 24,000~27,000정), 14년식(27.9~28.2만 정)·94식(7.0~7.2만 정)·베식(3,000~6,000정), 4식 자동소총 시제(완성 100~125정 vs 부품 포함 250정) 편차
4. 권장 검증 방법 및 1차 사료:
조병창 일련번호 블록 건너뛰기(100식), 1945년 공습·해외 조병창 원장 소실, 기병총/수출분/미인도분 산입 기준 차이 1차 조병창 원장 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-617_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-617"
  target_doc: "JP_05-infantry-equipment_part1"
  github_path: "japan/05-infantry-equipment.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
