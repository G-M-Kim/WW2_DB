---
issue_id: "ISSUE-247"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "FR_14-territory"
github_path: "france/14-territory.md"
canonical_md_path: "content/track_b_countries/france/14-territory.md"
supplement_target_path: "content/supplements/track_b/ISSUE-247_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-247] 1939년 프랑스 식민지 제국 총면적 및 사하라·1939 하타이·1941 태국 할양지 실측 면적 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-247`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/14-territory.md`
- **관련 문서/파트:** `FR_14-territory`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
제국 총면적 남극 제외 약 1,230만~1,285만 km² vs 남극 아델리 랜드(43.2만 km²)·사하라 확장 포함 1,300만+ km²; 1941 도쿄 조약 태국 할양지 약 65,000 vs 67,000~69,000 km² 편차

## 3. 원인 분석 및 권장 검증 방법
사하라 미확정 국경(알제리 남부·AOF·AEF)·남극 및 뉴헤브리디스 공동통치령 포함 여부, 캄보디아·라오스 산악 국경 측량 기준 차이. SGF·식민지부 연감 및 ANOM 1차 통계 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-247]
1. 대상 정본 문서: FR_14-territory (france/14-territory.md)
2. 검증 주제: 1939년 프랑스 식민지 제국 총면적 및 사하라·1939 하타이·1941 태국 할양지 실측 면적 대조
3. 미해결/불일치 쟁점:
제국 총면적 남극 제외 약 1,230만~1,285만 km² vs 남극 아델리 랜드(43.2만 km²)·사하라 확장 포함 1,300만+ km²; 1941 도쿄 조약 태국 할양지 약 65,000 vs 67,000~69,000 km² 편차
4. 권장 검증 방법 및 1차 사료:
사하라 미확정 국경(알제리 남부·AOF·AEF)·남극 및 뉴헤브리디스 공동통치령 포함 여부, 캄보디아·라오스 산악 국경 측량 기준 차이. SGF·식민지부 연감 및 ANOM 1차 통계 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-247_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-247"
  target_doc: "FR_14-territory"
  github_path: "france/14-territory.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
