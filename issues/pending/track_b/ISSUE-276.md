---
issue_id: "ISSUE-276"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "FR_21-naval-doctrine"
github_path: "france/21-naval-doctrine.md"
canonical_md_path: "content/track_b_countries/france/21-naval-doctrine.md"
supplement_target_path: "content/supplements/track_b/ISSUE-276_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-276] 1942-11-27 툴롱 자침 척수(77척 vs 90척+)·1940 덩케르크 프랑스 해군 수송 인원 및 주요 해전 1차 보고서 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-276`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/21-naval-doctrine.md`
- **관련 문서/파트:** `FR_21-naval-doctrine`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
툴롱 자침 표준 집계 77척(약 22.5~23.5만 톤, S2·S4·S7) vs 보조정 포함 90척+; 덩케르크 프랑스군 총 철수 11~12.3만 명 vs 프랑스 선박 직접 수송 4.8~5만 명; 제노바·코창·카사블랑카 해전 세부 포탄·손실 대조 필요

## 3. 원인 분석 및 권장 검증 방법
정규 전투함 대 보조정·기준/만재 배수량 기준 및 탑승 국적 대 수송 선박 국적 구분 차이. SHD Marine 1차 작전보고서 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-276]
1. 대상 정본 문서: FR_21-naval-doctrine (france/21-naval-doctrine.md)
2. 검증 주제: 1942-11-27 툴롱 자침 척수(77척 vs 90척+)·1940 덩케르크 프랑스 해군 수송 인원 및 주요 해전 1차 보고서 대조
3. 미해결/불일치 쟁점:
툴롱 자침 표준 집계 77척(약 22.5~23.5만 톤, S2·S4·S7) vs 보조정 포함 90척+; 덩케르크 프랑스군 총 철수 11~12.3만 명 vs 프랑스 선박 직접 수송 4.8~5만 명; 제노바·코창·카사블랑카 해전 세부 포탄·손실 대조 필요
4. 권장 검증 방법 및 1차 사료:
정규 전투함 대 보조정·기준/만재 배수량 기준 및 탑승 국적 대 수송 선박 국적 구분 차이. SHD Marine 1차 작전보고서 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-276_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-276"
  target_doc: "FR_21-naval-doctrine"
  github_path: "france/21-naval-doctrine.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
