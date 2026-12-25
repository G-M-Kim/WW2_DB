---
issue_id: "ISSUE-035"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_03-naval-vessels"
github_path: "germany/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/germany/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-035_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-035] 노획·접수 함정(TA·UIT) 실제 가동 척수 및 미완성 함정(Graf Zeppelin·H-39) 공정률·침몰 경위 검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-035`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/03-naval-vessels.md`
- **관련 문서/파트:** `DE_03-naval-vessels`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
TA 14~49 계열 30여 척 이상 편입 vs 실전 투입 20~30여 척; UIT 20여 척 접수 vs 극동 실전 운용 4척(UIT 22~25); Graf Zeppelin 1943-01 공정률 85% vs 90~95% 추정 및 1947-08 소련 표적함 시험 보고서 대조

## 3. 원인 분석 및 권장 검증 방법
이탈리아 조선소 미완성·공습 파괴 선체 포함 기준 및 선체·기관 공정 vs 함재기 통합 공정 분리 평가 차이. Gröner Vol. 1·4~8, Breyer 및 BA-MA·소련 해군 보고서 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-035]
1. 대상 정본 문서: DE_03-naval-vessels (germany/03-naval-vessels.md)
2. 검증 주제: 노획·접수 함정(TA·UIT) 실제 가동 척수 및 미완성 함정(Graf Zeppelin·H-39) 공정률·침몰 경위 검증
3. 미해결/불일치 쟁점:
TA 14~49 계열 30여 척 이상 편입 vs 실전 투입 20~30여 척; UIT 20여 척 접수 vs 극동 실전 운용 4척(UIT 22~25); Graf Zeppelin 1943-01 공정률 85% vs 90~95% 추정 및 1947-08 소련 표적함 시험 보고서 대조
4. 권장 검증 방법 및 1차 사료:
이탈리아 조선소 미완성·공습 파괴 선체 포함 기준 및 선체·기관 공정 vs 함재기 통합 공정 분리 평가 차이. Gröner Vol. 1·4~8, Breyer 및 BA-MA·소련 해군 보고서 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-035_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-035"
  target_doc: "DE_03-naval-vessels"
  github_path: "germany/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
