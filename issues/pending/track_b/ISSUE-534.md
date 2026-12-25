---
issue_id: "ISSUE-534"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-20"
related_doc: "US_13-historical-place-names"
github_path: "united-states/13-historical-place-names.md"
canonical_md_path: "content/track_b_countries/united-states/13-historical-place-names.md"
supplement_target_path: "content/supplements/track_b/ISSUE-534_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-534] 태평양 전구(POA/SWPA) 도서 14개 항목 일본 남양청·점령지 강제 개명 및 미 해군 해도 원표 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-534`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/13-historical-place-names.md`
- **관련 문서/파트:** `US_13-historical-place-names`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
괌(오미야지마→Hagåtña)·웨이크(오토리시마)·애투(아쓰타지마)·키스카(나루카미지마), Truk→Chuuk·Eniwetok→Enewetak·Ponape→Pohnpei·Hollandia→Jayapura·Iwo Jima→Iō-tō(2007) 전환을 메타데이터 확인 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
U.S. Navy Hydrographic Office 1942~45년 해도·UN 신탁통치령(TTPI) 기록(S4) 및 일본 국토지리원 관보 직접 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-534]
1. 대상 정본 문서: US_13-historical-place-names (united-states/13-historical-place-names.md)
2. 검증 주제: 태평양 전구(POA/SWPA) 도서 14개 항목 일본 남양청·점령지 강제 개명 및 미 해군 해도 원표 대조
3. 미해결/불일치 쟁점:
괌(오미야지마→Hagåtña)·웨이크(오토리시마)·애투(아쓰타지마)·키스카(나루카미지마), Truk→Chuuk·Eniwetok→Enewetak·Ponape→Pohnpei·Hollandia→Jayapura·Iwo Jima→Iō-tō(2007) 전환을 메타데이터 확인 상태로 수록
4. 권장 검증 방법 및 1차 사료:
U.S. Navy Hydrographic Office 1942~45년 해도·UN 신탁통치령(TTPI) 기록(S4) 및 일본 국토지리원 관보 직접 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-534_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-534"
  target_doc: "US_13-historical-place-names"
  github_path: "united-states/13-historical-place-names.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
