---
issue_id: "ISSUE-499"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-20"
related_doc: "US_07-combat-personnel_part3"
github_path: "united-states/07-combat-personnel.md"
canonical_md_path: "content/track_b_countries/united-states/07-combat-personnel.md"
supplement_target_path: "content/supplements/track_b/ISSUE-499_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-499] 보잉턴 AVG 격추·터스키기 피호위 손실·도스 구출 인원·명예훈장 총수·소이폭격 사망자 편차

## 1. 기본 정보
- **이슈 ID:** `ISSUE-499`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/07-combat-personnel.md`
- **관련 문서/파트:** `US_07-combat-personnel_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
보잉턴 26 vs 28기(AVG 2~3.5 vs 6기), 터스키기 피호위 폭격기 손실 대중통설 0기 vs AFHRA 2007 조사 25~27기, 도스 구출 50 vs 75 vs 100명, 명예훈장 전시 433~440명 vs 재심 포함 472~473명, 1945년 대일 소이폭격 누적 사망자 24만~33만(USSBS) vs 35만~50만 명

## 3. 원인 분석 및 권장 검증 방법
USAF Study No. 85(P3-S2), AFHRA 2007 보고서(P3-S6), CMH 명예훈장 표창장 원문(P3-S4) 및 USSBS 폭격조사 원문(P3-S1/S3) 직접 대조로 확정 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-499]
1. 대상 정본 문서: US_07-combat-personnel_part3 (united-states/07-combat-personnel.md)
2. 검증 주제: 보잉턴 AVG 격추·터스키기 피호위 손실·도스 구출 인원·명예훈장 총수·소이폭격 사망자 편차
3. 미해결/불일치 쟁점:
보잉턴 26 vs 28기(AVG 2~3.5 vs 6기), 터스키기 피호위 폭격기 손실 대중통설 0기 vs AFHRA 2007 조사 25~27기, 도스 구출 50 vs 75 vs 100명, 명예훈장 전시 433~440명 vs 재심 포함 472~473명, 1945년 대일 소이폭격 누적 사망자 24만~33만(USSBS) vs 35만~50만 명
4. 권장 검증 방법 및 1차 사료:
USAF Study No. 85(P3-S2), AFHRA 2007 보고서(P3-S6), CMH 명예훈장 표창장 원문(P3-S4) 및 USSBS 폭격조사 원문(P3-S1/S3) 직접 대조로 확정 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-499_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-499"
  target_doc: "US_07-combat-personnel_part3"
  github_path: "united-states/07-combat-personnel.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
