---
issue_id: "ISSUE-558"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-20"
related_doc: "US_19-naval-bases-start"
github_path: "united-states/19-naval-bases-start.md"
canonical_md_path: "content/track_b_countries/united-states/19-naval-bases-start.md"
supplement_target_path: "content/supplements/track_b/ISSUE-558_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-558] 진주만 레드힐 지하 유류고·지상 비축량(450만 bbl) 및 카비테 폭격/부유독 Dewey 대피 일지 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-558`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/19-naval-bases-start.md`
- **관련 문서/파트:** `US_19-naval-bases-start`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
레드힐(1940-12 착공→1942-09 첫 탱크→1943-09 완공), 1941-12-07 지상 중유탱크 ~450만 bbl, 1941-12-10 카비테 해군공창 폭격 손실 및 부유독 Dewey(~18,500t급) 마리벨레스 대피 기록을 메타데이터 확인 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
BuDocks 공식사(S2), Morison 해군사 Vol. 3(S3), 미 의회 진주만 조사 보고서(S4) 1차 원문 확인 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-558]
1. 대상 정본 문서: US_19-naval-bases-start (united-states/19-naval-bases-start.md)
2. 검증 주제: 진주만 레드힐 지하 유류고·지상 비축량(450만 bbl) 및 카비테 폭격/부유독 Dewey 대피 일지 대조
3. 미해결/불일치 쟁점:
레드힐(1940-12 착공→1942-09 첫 탱크→1943-09 완공), 1941-12-07 지상 중유탱크 ~450만 bbl, 1941-12-10 카비테 해군공창 폭격 손실 및 부유독 Dewey(~18,500t급) 마리벨레스 대피 기록을 메타데이터 확인 상태로 수록
4. 권장 검증 방법 및 1차 사료:
BuDocks 공식사(S2), Morison 해군사 Vol. 3(S3), 미 의회 진주만 조사 보고서(S4) 1차 원문 확인 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-558_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-558"
  target_doc: "US_19-naval-bases-start"
  github_path: "united-states/19-naval-bases-start.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
