---
issue_id: "ISSUE-671"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-22"
related_doc: "JP_12-population"
github_path: "japan/12-population.md"
canonical_md_path: "content/track_b_countries/japan/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-671_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24"
---

# [ISSUE-671] 일본인 전시 총사망자(후생성 310만 vs Dower 260~270만)·아사 60% 비중·본토 공습/원폭/오키나와/만주/시베리아 사망자 원표 교차검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-671`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-22
- **원본 문서 경로:** `content/track_b_countries/japan/12-population.md`
- **관련 문서/파트:** `JP_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
군인·군속 212만 vs 230만, 본토 공습(USSBS 33만 vs 일본 정부 50만+), 원폭 급성 15~21만 vs 장기 후유증, 중일전쟁·식민지 전몰자 포함 범위 편차

## 3. 원인 분석 및 권장 검증 방법
집계 시기·원폭 만발성 질환·식민지 전몰자 포함 기준 차이; 후생성 《인양과 원호 30년사》 및 USSBS NARA RG 243 원표 교차 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-671]
1. 대상 정본 문서: JP_12-population (japan/12-population.md)
2. 검증 주제: 일본인 전시 총사망자(후생성 310만 vs Dower 260~270만)·아사 60% 비중·본토 공습/원폭/오키나와/만주/시베리아 사망자 원표 교차검증
3. 미해결/불일치 쟁점:
군인·군속 212만 vs 230만, 본토 공습(USSBS 33만 vs 일본 정부 50만+), 원폭 급성 15~21만 vs 장기 후유증, 중일전쟁·식민지 전몰자 포함 범위 편차
4. 권장 검증 방법 및 1차 사료:
집계 시기·원폭 만발성 질환·식민지 전몰자 포함 기준 차이; 후생성 《인양과 원호 30년사》 및 USSBS NARA RG 243 원표 교차 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-671_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-671"
  target_doc: "JP_12-population"
  github_path: "japan/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
