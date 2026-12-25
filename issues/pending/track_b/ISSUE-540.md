---
issue_id: "ISSUE-540"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-20"
related_doc: "US_15-resources"
github_path: "united-states/15-resources.md"
canonical_md_path: "content/track_b_countries/united-states/15-resources.md"
supplement_target_path: "content/supplements/track_b/ISSUE-540_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-540] 미 광무국 Minerals Yearbook(1939~1946) 6대 전략자원 연도별 생산·수입 원표 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-540`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/15-resources.md`
- **관련 문서/파트:** `US_15-resources`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
원유(12.6→17.1억 bbl), 조강(5,280만→8,964만 쇼트톤), 철광석(1.05억 롱톤), 아칸소 보크사이트(37.5만→623만 롱톤), 1차 알루미늄(16.4만→92만 쇼트톤), 마그네슘(55배), 텅스텐(4,287→11,945 쇼트톤)·몰리브덴 원표를 메타데이터 확인 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
U.S. Bureau of Mines Minerals Yearbook 1939–1946 및 Historical Statistics(S1) 원문 표 직접 열람으로 쇼트톤/롱톤/배럴 단위 및 페이지·표 번호 확정 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-540]
1. 대상 정본 문서: US_15-resources (united-states/15-resources.md)
2. 검증 주제: 미 광무국 Minerals Yearbook(1939~1946) 6대 전략자원 연도별 생산·수입 원표 대조
3. 미해결/불일치 쟁점:
원유(12.6→17.1억 bbl), 조강(5,280만→8,964만 쇼트톤), 철광석(1.05억 롱톤), 아칸소 보크사이트(37.5만→623만 롱톤), 1차 알루미늄(16.4만→92만 쇼트톤), 마그네슘(55배), 텅스텐(4,287→11,945 쇼트톤)·몰리브덴 원표를 메타데이터 확인 상태로 수록
4. 권장 검증 방법 및 1차 사료:
U.S. Bureau of Mines Minerals Yearbook 1939–1946 및 Historical Statistics(S1) 원문 표 직접 열람으로 쇼트톤/롱톤/배럴 단위 및 페이지·표 번호 확정 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-540_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-540"
  target_doc: "US_15-resources"
  github_path: "united-states/15-resources.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
