---
issue_id: "ISSUE-258"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-19"
related_doc: "FR_17-industrial-centers-end"
github_path: "france/17-industrial-centers-end.md"
canonical_md_path: "content/track_b_countries/france/17-industrial-centers-end.md"
supplement_target_path: "content/supplements/track_b/ISSUE-258_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-258] 프랑스 피해배상자문위(CCDR, S1)·INSEE 공식 연감(S2) 1945-05 본토 18개 공업단지 물리적 파괴율·반출량·가동률 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-258`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/17-industrial-centers-end.md`
- **관련 문서/파트:** `FR_17-industrial-centers-end`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1945-05 파리(30~40%), 노르-파드칼레(45~55%), 로렌(15~25%), 알프스(45~55%) 등 18개 거점의 물리적 설비 잔존율 및 실질 가동률을 2차 학술 문헌 및 메타데이터 기준으로 수록; CCDR 포괄 배상 피해액과 전후 경제사 순수 자본파괴율(10~15%대, 해안·교통 70~95%) 간 범위 편차 확인

## 3. 원인 분석 및 권장 검증 방법
CCDR 전 9권 원문 백서 및 INSEE 1945~1946 공식 통계연감 직접 열람으로 단지별 월별 가동률·기계 반출량 교차검증 후 열람 상태 갱신

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-258]
1. 대상 정본 문서: FR_17-industrial-centers-end (france/17-industrial-centers-end.md)
2. 검증 주제: 프랑스 피해배상자문위(CCDR, S1)·INSEE 공식 연감(S2) 1945-05 본토 18개 공업단지 물리적 파괴율·반출량·가동률 1차 대조
3. 미해결/불일치 쟁점:
1945-05 파리(30~40%), 노르-파드칼레(45~55%), 로렌(15~25%), 알프스(45~55%) 등 18개 거점의 물리적 설비 잔존율 및 실질 가동률을 2차 학술 문헌 및 메타데이터 기준으로 수록; CCDR 포괄 배상 피해액과 전후 경제사 순수 자본파괴율(10~15%대, 해안·교통 70~95%) 간 범위 편차 확인
4. 권장 검증 방법 및 1차 사료:
CCDR 전 9권 원문 백서 및 INSEE 1945~1946 공식 통계연감 직접 열람으로 단지별 월별 가동률·기계 반출량 교차검증 후 열람 상태 갱신

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-258_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-258"
  target_doc: "FR_17-industrial-centers-end"
  github_path: "france/17-industrial-centers-end.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
