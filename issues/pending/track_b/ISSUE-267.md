---
issue_id: "ISSUE-267"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "FR_19-naval-bases-start"
github_path: "france/19-naval-bases-start.md"
canonical_md_path: "content/track_b_countries/france/19-naval-bases-start.md"
supplement_target_path: "content/supplements/track_b/ISSUE-267_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-267] WW2_Archive_RUBRIC_FACILITIES 4.2절 '툴롱(5~6점란)' 예시 표기 대 1939-09 실측 제원(8점) 정합성 검토

## 1. 기본 정보
- **이슈 ID:** `ISSUE-267`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/19-naval-bases-start.md`
- **관련 문서/파트:** `FR_19-naval-bases-start`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
RUBRIC 4.2절 예시표에는 툴롱이 5~6점란에 표기되었으나, 1939-09 실측상 422m급 Vauban 독 2기 포함 건선거 11기·최대 공창·340mm 포대·지중해 주력함대 모항(15척+ 주력함·순양함)으로 지표 A·B·C 모두 브레스트(8점)와 동급임을 확인해 8점으로 교정 판정

## 3. 원인 분석 및 권장 검증 방법
추후 WW2_Archive_RUBRIC_FACILITIES v1.1 개정 시 툴롱 예시 위치를 7~8점란으로 보정할지 여부 최종 검토 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-267]
1. 대상 정본 문서: FR_19-naval-bases-start (france/19-naval-bases-start.md)
2. 검증 주제: WW2_Archive_RUBRIC_FACILITIES 4.2절 '툴롱(5~6점란)' 예시 표기 대 1939-09 실측 제원(8점) 정합성 검토
3. 미해결/불일치 쟁점:
RUBRIC 4.2절 예시표에는 툴롱이 5~6점란에 표기되었으나, 1939-09 실측상 422m급 Vauban 독 2기 포함 건선거 11기·최대 공창·340mm 포대·지중해 주력함대 모항(15척+ 주력함·순양함)으로 지표 A·B·C 모두 브레스트(8점)와 동급임을 확인해 8점으로 교정 판정
4. 권장 검증 방법 및 1차 사료:
추후 WW2_Archive_RUBRIC_FACILITIES v1.1 개정 시 툴롱 예시 위치를 7~8점란으로 보정할지 여부 최종 검토 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-267_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-267"
  target_doc: "FR_19-naval-bases-start"
  github_path: "france/19-naval-bases-start.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
