---
issue_id: "ISSUE-129"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-17"
related_doc: "DE_17-industrial-centers-end"
github_path: "germany/17-industrial-centers-end.md"
canonical_md_path: "content/track_b_countries/germany/17-industrial-centers-end.md"
supplement_target_path: "content/supplements/track_b/ISSUE-129_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-129] 1945년 5월 독일 공업 파괴율(건물 40~80%) vs 고정자본 잔존율(75~85%) 및 최종 군수생산지수 통계 공백 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-129`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-17
- **원본 문서 경로:** `content/track_b_countries/germany/17-industrial-centers-end.md`
- **관련 문서/파트:** `DE_17-industrial-centers-end`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
도시 건물 파괴율 40~80% vs 고정자본(기계·설비) 잔존율 1944 정점 대비 80~85%(1936 대비 110%+); Wagenführ 1945-03 군수지수 145 vs 1945-04~05 실질 인도량 0~10% 미만 편차

## 3. 원인 분석 및 권장 검증 방법
Wagenführ(S2) 부록표 및 Abelshauser(S4) 원문 대조로 1936·1939·1944·1945 고정자본 스톡 지수 및 점령지대별 해체율(Demontage 30~45% vs 소련 집계) 검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-129]
1. 대상 정본 문서: DE_17-industrial-centers-end (germany/17-industrial-centers-end.md)
2. 검증 주제: 1945년 5월 독일 공업 파괴율(건물 40~80%) vs 고정자본 잔존율(75~85%) 및 최종 군수생산지수 통계 공백 대조
3. 미해결/불일치 쟁점:
도시 건물 파괴율 40~80% vs 고정자본(기계·설비) 잔존율 1944 정점 대비 80~85%(1936 대비 110%+); Wagenführ 1945-03 군수지수 145 vs 1945-04~05 실질 인도량 0~10% 미만 편차
4. 권장 검증 방법 및 1차 사료:
Wagenführ(S2) 부록표 및 Abelshauser(S4) 원문 대조로 1936·1939·1944·1945 고정자본 스톡 지수 및 점령지대별 해체율(Demontage 30~45% vs 소련 집계) 검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-129_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-129"
  target_doc: "DE_17-industrial-centers-end"
  github_path: "germany/17-industrial-centers-end.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
