---
issue_id: "ISSUE-250"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-19"
related_doc: "FR_15-resources"
github_path: "france/15-resources.md"
canonical_md_path: "content/track_b_countries/france/15-resources.md"
supplement_target_path: "content/supplements/track_b/ISSUE-250_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-250] 프랑스 공식 광공업 통계연보(S1)·국제연맹 연감(S2)·미 광무국 Minerals Yearbook(S3) 및 학술서(S4~S9) 원문·페이지 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-250`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/15-resources.md`
- **관련 문서/파트:** `FR_15-resources`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1937~1945 6대 전략자원(석유·철강/철광석/석탄·고무·보크사이트/알루미늄·크롬·텅스텐) 연도별 생산·수입·비축 통계를 메타데이터 확인·2차 인용 상태로 수록; 정확한 표 번호·페이지 및 정광/금속 환산 기준 원문 미대조

## 3. 원인 분석 및 권장 검증 방법
SGF/INSEE 광산국 통계연보, League of Nations Statistical Year-Book, U.S. Bureau of Mines Minerals Yearbook 및 학술서(S4~S9) 원문 직접 열람으로 교차검증 후 열람 상태 갱신

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-250]
1. 대상 정본 문서: FR_15-resources (france/15-resources.md)
2. 검증 주제: 프랑스 공식 광공업 통계연보(S1)·국제연맹 연감(S2)·미 광무국 Minerals Yearbook(S3) 및 학술서(S4~S9) 원문·페이지 대조
3. 미해결/불일치 쟁점:
1937~1945 6대 전략자원(석유·철강/철광석/석탄·고무·보크사이트/알루미늄·크롬·텅스텐) 연도별 생산·수입·비축 통계를 메타데이터 확인·2차 인용 상태로 수록; 정확한 표 번호·페이지 및 정광/금속 환산 기준 원문 미대조
4. 권장 검증 방법 및 1차 사료:
SGF/INSEE 광산국 통계연보, League of Nations Statistical Year-Book, U.S. Bureau of Mines Minerals Yearbook 및 학술서(S4~S9) 원문 직접 열람으로 교차검증 후 열람 상태 갱신

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-250_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-250"
  target_doc: "FR_15-resources"
  github_path: "france/15-resources.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
