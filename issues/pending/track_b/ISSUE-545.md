---
issue_id: "ISSUE-545"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-20"
related_doc: "US_16-industrial-centers-start"
github_path: "united-states/16-industrial-centers-start.md"
canonical_md_path: "content/track_b_countries/united-states/16-industrial-centers-start.md"
supplement_target_path: "content/supplements/track_b/ISSUE-545_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-545] 1941년 지구별 조강 생산 점유율(피츠버그·시카고·버밍엄) 및 걸프 연안 정유 비중 원표 확인

## 1. 기본 정보
- **이슈 ID:** `ISSUE-545`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/16-industrial-centers-start.md`
- **관련 문서/파트:** `US_16-industrial-centers-start`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
피츠버그-영스타운(미국 조강 35~40%, 2,800~3,200만 쇼트톤), 시카고-게리(18~20%, 1,500~1,600만 쇼트톤), 버밍엄(4~5%), 걸프 연안 정유(30~35%+) 수치를 메타데이터 확인 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
AISI 1941년 통계 및 U.S. Bureau of Mines Minerals Yearbook 1941–1942(S1) 원문 표 직접 확인 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-545]
1. 대상 정본 문서: US_16-industrial-centers-start (united-states/16-industrial-centers-start.md)
2. 검증 주제: 1941년 지구별 조강 생산 점유율(피츠버그·시카고·버밍엄) 및 걸프 연안 정유 비중 원표 확인
3. 미해결/불일치 쟁점:
피츠버그-영스타운(미국 조강 35~40%, 2,800~3,200만 쇼트톤), 시카고-게리(18~20%, 1,500~1,600만 쇼트톤), 버밍엄(4~5%), 걸프 연안 정유(30~35%+) 수치를 메타데이터 확인 상태로 수록
4. 권장 검증 방법 및 1차 사료:
AISI 1941년 통계 및 U.S. Bureau of Mines Minerals Yearbook 1941–1942(S1) 원문 표 직접 확인 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-545_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-545"
  target_doc: "US_16-industrial-centers-start"
  github_path: "united-states/16-industrial-centers-start.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
