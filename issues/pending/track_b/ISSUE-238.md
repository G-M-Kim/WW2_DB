---
issue_id: "ISSUE-238"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-19"
related_doc: "FR_12-population"
github_path: "france/12-population.md"
canonical_md_path: "content/track_b_countries/france/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-238_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-238] SGF 1936·INSEE 1946 국세조사(S1~S2)·INED 전시 인구동태(S3) 및 학술서(S4~S9) 원문·페이지 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-238`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/12-population.md`
- **관련 문서/파트:** `FR_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1936~1946년 본토 총인구·자연동태·외국인·경제활동인구 통계를 메타데이터 확인·2차 인용 상태로 수록; 1941~1944년 87개 주 행정통계(알자스-모젤 제외) 대 90개 주 복원 추계 보정 수치 원문 미대조

## 3. 원인 분석 및 권장 검증 방법
SGF 1936·INSEE 1946 공식 인구조사 원문 및 INED Population 학술지·Dupâquier(S4) 원문 직접 열람으로 표 번호·페이지 교차검증 후 열람 상태 갱신

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-238]
1. 대상 정본 문서: FR_12-population (france/12-population.md)
2. 검증 주제: SGF 1936·INSEE 1946 국세조사(S1~S2)·INED 전시 인구동태(S3) 및 학술서(S4~S9) 원문·페이지 대조
3. 미해결/불일치 쟁점:
1936~1946년 본토 총인구·자연동태·외국인·경제활동인구 통계를 메타데이터 확인·2차 인용 상태로 수록; 1941~1944년 87개 주 행정통계(알자스-모젤 제외) 대 90개 주 복원 추계 보정 수치 원문 미대조
4. 권장 검증 방법 및 1차 사료:
SGF 1936·INSEE 1946 공식 인구조사 원문 및 INED Population 학술지·Dupâquier(S4) 원문 직접 열람으로 표 번호·페이지 교차검증 후 열람 상태 갱신

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-238_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-238"
  target_doc: "FR_12-population"
  github_path: "france/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
