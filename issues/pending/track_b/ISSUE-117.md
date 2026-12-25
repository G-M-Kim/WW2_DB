---
issue_id: "ISSUE-117"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_14-territory"
github_path: "germany/14-territory.md"
canonical_md_path: "content/track_b_countries/germany/14-territory.md"
supplement_target_path: "content/supplements/track_b/ISSUE-117_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-117] 1941~1942 대독일국 합병지 및 최대 실효 지배권 총면적 집계 범위 차이

## 1. 기본 정보
- **이슈 ID:** `ISSUE-117`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/14-territory.md`
- **관련 문서/파트:** `DE_14-territory`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
대독일국: 공식합병 약 676,000~680,000 km² vs CdZ·보호령 포함 약 783,000~787,000 km² vs 총독부 포함 약 928,000~932,000 km²; 1942-11 최대 지배권: 직접 점령 약 2.9~3.3M km² vs 위성·동맹국 포함 3.5~4.0M+ km²; RKO 관할 면적 약 370,000~385,000 vs ~460,000 km²

## 3. 원인 분석 및 권장 검증 방법
CdZ 준합병지·총독부·비시 남부·동맹국 포함 기준 및 동부전선 민정-군정 월별 경계 이관 시점 상이. MGFA Bd. 5/1·5/2 원문 표 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-117]
1. 대상 정본 문서: DE_14-territory (germany/14-territory.md)
2. 검증 주제: 1941~1942 대독일국 합병지 및 최대 실효 지배권 총면적 집계 범위 차이
3. 미해결/불일치 쟁점:
대독일국: 공식합병 약 676,000~680,000 km² vs CdZ·보호령 포함 약 783,000~787,000 km² vs 총독부 포함 약 928,000~932,000 km²; 1942-11 최대 지배권: 직접 점령 약 2.9~3.3M km² vs 위성·동맹국 포함 3.5~4.0M+ km²; RKO 관할 면적 약 370,000~385,000 vs ~460,000 km²
4. 권장 검증 방법 및 1차 사료:
CdZ 준합병지·총독부·비시 남부·동맹국 포함 기준 및 동부전선 민정-군정 월별 경계 이관 시점 상이. MGFA Bd. 5/1·5/2 원문 표 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-117_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-117"
  target_doc: "DE_14-territory"
  github_path: "germany/14-territory.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
