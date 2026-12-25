---
issue_id: "ISSUE-683"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-22"
related_doc: "JP_15-resources"
github_path: "japan/15-resources.md"
canonical_md_path: "content/track_b_countries/japan/15-resources.md"
supplement_target_path: "content/supplements/track_b/ISSUE-683_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24"
---

# [ISSUE-683] 1937~1945 조강·철광석·원료탄·보크사이트·1차 알루미늄 본토 vs 외지(조선·대만·만주) 분리 원표 검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-683`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-22
- **원본 문서 경로:** `content/track_b_countries/japan/15-resources.md`
- **관련 문서/파트:** `JP_15-resources`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
본토 조강 765만 MT vs 제국 900~960만 MT, 본토 알루미늄 11.0~11.4만 vs 제국 13.7~14.0만 MT, 인조석유 10~20만 vs 푸순 셰일오일 포함 25~30만 kl+ 편차

## 3. 원인 분석 및 권장 검증 방법
《일본장기통계총람》·기획원 물자동원계획(JACAR 원문) 분리 집계 원표 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-683]
1. 대상 정본 문서: JP_15-resources (japan/15-resources.md)
2. 검증 주제: 1937~1945 조강·철광석·원료탄·보크사이트·1차 알루미늄 본토 vs 외지(조선·대만·만주) 분리 원표 검증
3. 미해결/불일치 쟁점:
본토 조강 765만 MT vs 제국 900~960만 MT, 본토 알루미늄 11.0~11.4만 vs 제국 13.7~14.0만 MT, 인조석유 10~20만 vs 푸순 셰일오일 포함 25~30만 kl+ 편차
4. 권장 검증 방법 및 1차 사료:
《일본장기통계총람》·기획원 물자동원계획(JACAR 원문) 분리 집계 원표 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-683_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-683"
  target_doc: "JP_15-resources"
  github_path: "japan/15-resources.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
