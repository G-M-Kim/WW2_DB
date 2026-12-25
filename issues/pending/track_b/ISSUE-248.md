---
issue_id: "ISSUE-248"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "FR_14-territory"
github_path: "france/14-territory.md"
canonical_md_path: "content/track_b_countries/france/14-territory.md"
supplement_target_path: "content/supplements/track_b/ISSUE-248_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-248] 1940~1943년 프랑스 본토 6~7대 분할 구역(점령지·자유지대·북부/동부 금지구역·알자스-모젤·이탈리아 1/2단계) 세부 면적·경계 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-248`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/14-territory.md`
- **관련 문서/파트:** `FR_14-territory`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1940-06 독일 점령지 약 55~60%(30.4만~33만 km²) vs 비시 자유지대 약 40~45%(22만~24.5만 km²) 편차; 13개 분할 데파르트망별 세부 면적 및 이탈리아 2단계(4.5만~5만 km²) 경계 미대조

## 3. 원인 분석 및 권장 검증 방법
알자스-모젤(14,522 km²)·북부 금지구역(12,414 km²)의 파리 MBF 점령지 합산 여부 및 휴전 분할선 세부 코뮌 경계 차이. SHD·Archives nationales 1차 군사지도 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-248]
1. 대상 정본 문서: FR_14-territory (france/14-territory.md)
2. 검증 주제: 1940~1943년 프랑스 본토 6~7대 분할 구역(점령지·자유지대·북부/동부 금지구역·알자스-모젤·이탈리아 1/2단계) 세부 면적·경계 대조
3. 미해결/불일치 쟁점:
1940-06 독일 점령지 약 55~60%(30.4만~33만 km²) vs 비시 자유지대 약 40~45%(22만~24.5만 km²) 편차; 13개 분할 데파르트망별 세부 면적 및 이탈리아 2단계(4.5만~5만 km²) 경계 미대조
4. 권장 검증 방법 및 1차 사료:
알자스-모젤(14,522 km²)·북부 금지구역(12,414 km²)의 파리 MBF 점령지 합산 여부 및 휴전 분할선 세부 코뮌 경계 차이. SHD·Archives nationales 1차 군사지도 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-248_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-248"
  target_doc: "FR_14-territory"
  github_path: "france/14-territory.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
