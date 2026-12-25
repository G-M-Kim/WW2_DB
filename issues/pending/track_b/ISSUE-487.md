---
issue_id: "ISSUE-487"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-20"
related_doc: "US_06-essential-technology_part3"
github_path: "united-states/06-essential-technology.md"
canonical_md_path: "content/track_b_countries/united-states/06-essential-technology.md"
supplement_target_path: "content/supplements/track_b/ISSUE-487_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-487] 히로시마·나가사키 사망자/위력·맨해튼 비용/인력·페니실린·GR-S·TDR-1/JB-2 통계 편차

## 1. 기본 정보
- **이슈 ID:** `ISSUE-487`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/06-essential-technology.md`
- **관련 문서/파트:** `US_06-essential-technology_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
히로시마 12.5~20kt vs 15kt(사망 9~14만)·나가사키 21kt(사망 6~8만), 맨해튼 $18.89억 vs $22억(동시 13만 vs 누적 50~60만), 페니실린 1945년 6.8조 단위, GR-S 롱톤 82~83만 vs 숏톤 92만, TDR-1 189 vs 195기·JB-2 1,385 vs 1,391기

## 3. 원인 분석 및 권장 검증 방법
집계 시점(1945년 말 vs 전후 누적·AEC 이관), 롱톤/숏톤 단위 혼용, 시제·미인수 기체 포함 기준 차이를 1차 원문 통계표(P3-S1~S8) 직접 대조해 확정 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-487]
1. 대상 정본 문서: US_06-essential-technology_part3 (united-states/06-essential-technology.md)
2. 검증 주제: 히로시마·나가사키 사망자/위력·맨해튼 비용/인력·페니실린·GR-S·TDR-1/JB-2 통계 편차
3. 미해결/불일치 쟁점:
히로시마 12.5~20kt vs 15kt(사망 9~14만)·나가사키 21kt(사망 6~8만), 맨해튼 $18.89억 vs $22억(동시 13만 vs 누적 50~60만), 페니실린 1945년 6.8조 단위, GR-S 롱톤 82~83만 vs 숏톤 92만, TDR-1 189 vs 195기·JB-2 1,385 vs 1,391기
4. 권장 검증 방법 및 1차 사료:
집계 시점(1945년 말 vs 전후 누적·AEC 이관), 롱톤/숏톤 단위 혼용, 시제·미인수 기체 포함 기준 차이를 1차 원문 통계표(P3-S1~S8) 직접 대조해 확정 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-487_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-487"
  target_doc: "US_06-essential-technology_part3"
  github_path: "united-states/06-essential-technology.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
