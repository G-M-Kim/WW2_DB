---
issue_id: "ISSUE-239"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "FR_12-population"
github_path: "france/12-population.md"
canonical_md_path: "content/track_b_countries/france/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-239_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-239] 1940년 프랑스 전역 정규군 전사자 및 제2차 세계대전 프랑스 전체 인명 손실 부문별 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-239`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/12-population.md`
- **관련 문서/파트:** `FR_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1940년 전역 전사자 전통 공식 집계 약 90,000~92,000명 vs SHD 전산화 재검증 58,000~65,000명(확장 최대 85,000명); 전체 직접 전쟁 사망자 약 55만~60만 명 vs 간접 초과사망·출생결손 포함 인구학적 총손실 약 110만~140만 명

## 3. 원인 분석 및 권장 검증 방법
실종자·비전투사·포로수용소 초기 사망자 분리 여부 및 직접 전쟁사망 대 간접 초과사망 집계 범위 차이. SHD 개인별 전사자 데이터베이스 및 INSEE·INED 1차 통계 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-239]
1. 대상 정본 문서: FR_12-population (france/12-population.md)
2. 검증 주제: 1940년 프랑스 전역 정규군 전사자 및 제2차 세계대전 프랑스 전체 인명 손실 부문별 대조
3. 미해결/불일치 쟁점:
1940년 전역 전사자 전통 공식 집계 약 90,000~92,000명 vs SHD 전산화 재검증 58,000~65,000명(확장 최대 85,000명); 전체 직접 전쟁 사망자 약 55만~60만 명 vs 간접 초과사망·출생결손 포함 인구학적 총손실 약 110만~140만 명
4. 권장 검증 방법 및 1차 사료:
실종자·비전투사·포로수용소 초기 사망자 분리 여부 및 직접 전쟁사망 대 간접 초과사망 집계 범위 차이. SHD 개인별 전사자 데이터베이스 및 INSEE·INED 1차 통계 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-239_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-239"
  target_doc: "FR_12-population"
  github_path: "france/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
