---
issue_id: "ISSUE-676"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-22"
related_doc: "JP_13-historical-place-names"
github_path: "japan/13-historical-place-names.md"
canonical_md_path: "content/track_b_countries/japan/13-historical-place-names.md"
supplement_target_path: "content/supplements/track_b/ISSUE-676_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24"
---

# [ISSUE-676] 오쿠노시마(독가스 섬) 지형도 삭제 최초 연도 및 마쓰시로 대본영 지하호 암호명·구역명 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-676`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-22
- **원본 문서 경로:** `content/track_b_countries/japan/13-historical-place-names.md`
- **관련 문서/파트:** `JP_13-historical-place-names`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-24`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
오쿠노시마 지형도 삭제 개시 연도(1938년설 vs 1930년대 초중반 판본 차이) 및 마쓰시로 지하호 육군 공식 암호명·굴착 구역명 1차 공문서 미대조

## 3. 원인 분석 및 권장 검증 방법
육지측량부 연도별 1:50,000 지형도 판본 및 육군성 지하호 건설 기록 교차 확인 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-676]
1. 대상 정본 문서: JP_13-historical-place-names (japan/13-historical-place-names.md)
2. 검증 주제: 오쿠노시마(독가스 섬) 지형도 삭제 최초 연도 및 마쓰시로 대본영 지하호 암호명·구역명 대조
3. 미해결/불일치 쟁점:
오쿠노시마 지형도 삭제 개시 연도(1938년설 vs 1930년대 초중반 판본 차이) 및 마쓰시로 지하호 육군 공식 암호명·굴착 구역명 1차 공문서 미대조
4. 권장 검증 방법 및 1차 사료:
육지측량부 연도별 1:50,000 지형도 판본 및 육군성 지하호 건설 기록 교차 확인 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-676_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-676"
  target_doc: "JP_13-historical-place-names"
  github_path: "japan/13-historical-place-names.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
