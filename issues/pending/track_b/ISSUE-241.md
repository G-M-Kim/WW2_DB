---
issue_id: "ISSUE-241"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "검증 대기"
registered_date: "2026-12-19"
related_doc: "FR_12-population"
github_path: "france/12-population.md"
canonical_md_path: "content/track_b_countries/france/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-241_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-241] 프랑스 식민지 제국 권역별 인구 추계 및 1939~1945년 식민지군 동원·전사·포로 학살 세부 1차 통계 검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-241`
- **상태:** `open` (미해결)
- **유형:** 검증 대기
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/12-population.md`
- **관련 문서/파트:** `FR_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
식민지 제국 1936~1939년 약 6,500만~7,000만 명(북아프리카·인도차이나·AOF·AEF·마다가스카르·레반트); 1943~1945년 해방군 내 식민지 원주민 약 23만~26만 명 vs 피에누아르 17.6만 명 분류 기준 차이 및 1940년 세네갈 저격병 학살·1944년 티아로예 사건 희생자 1차 통계 미대조

## 3. 원인 분석 및 권장 검증 방법
식민지 행정구역별 추계 편차 및 알제리 유럽계 분류 기준 상이. SHD(뱅센) 식민지군 기록 및 프랑스 해외영토문서보관소(ANOM) 1차 사료 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-241]
1. 대상 정본 문서: FR_12-population (france/12-population.md)
2. 검증 주제: 프랑스 식민지 제국 권역별 인구 추계 및 1939~1945년 식민지군 동원·전사·포로 학살 세부 1차 통계 검증
3. 미해결/불일치 쟁점:
식민지 제국 1936~1939년 약 6,500만~7,000만 명(북아프리카·인도차이나·AOF·AEF·마다가스카르·레반트); 1943~1945년 해방군 내 식민지 원주민 약 23만~26만 명 vs 피에누아르 17.6만 명 분류 기준 차이 및 1940년 세네갈 저격병 학살·1944년 티아로예 사건 희생자 1차 통계 미대조
4. 권장 검증 방법 및 1차 사료:
식민지 행정구역별 추계 편차 및 알제리 유럽계 분류 기준 상이. SHD(뱅센) 식민지군 기록 및 프랑스 해외영토문서보관소(ANOM) 1차 사료 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-241_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-241"
  target_doc: "FR_12-population"
  github_path: "france/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
