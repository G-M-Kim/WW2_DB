---
issue_id: "ISSUE-116"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-16"
related_doc: "DE_14-territory"
github_path: "germany/14-territory.md"
canonical_md_path: "content/track_b_countries/germany/14-territory.md"
supplement_target_path: "content/supplements/track_b/ISSUE-116_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-116] 제국통계연감(S1)·관보(S2)·조약문(S9~S10) 원문 호수·쪽수 및 세부 면적 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-116`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/14-territory.md`
- **관련 문서/파트:** `DE_14-territory`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Statistisches Jahrbuch(1938~1942), RGBl.(1938~1941), 베를린 선언·포츠담 협정(FRUS) 메타데이터 확인 및 MGFA·Mazower·Weinberg·Evans(S5~S8) 2차 인용 상태로 기록; 1937 Altreich(470,545 vs 470,714 km²) 및 1939 개전 대독일국(583,370 vs 633,786 km²) 수치 편차 확인

## 3. 원인 분석 및 권장 검증 방법
1차 통계연감·관보·조약집 원문 직접 열람으로 호수·쪽수·내수면 포함 기준 교차검증 후 열람 상태 갱신

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-116]
1. 대상 정본 문서: DE_14-territory (germany/14-territory.md)
2. 검증 주제: 제국통계연감(S1)·관보(S2)·조약문(S9~S10) 원문 호수·쪽수 및 세부 면적 1차 대조
3. 미해결/불일치 쟁점:
Statistisches Jahrbuch(1938~1942), RGBl.(1938~1941), 베를린 선언·포츠담 협정(FRUS) 메타데이터 확인 및 MGFA·Mazower·Weinberg·Evans(S5~S8) 2차 인용 상태로 기록; 1937 Altreich(470,545 vs 470,714 km²) 및 1939 개전 대독일국(583,370 vs 633,786 km²) 수치 편차 확인
4. 권장 검증 방법 및 1차 사료:
1차 통계연감·관보·조약집 원문 직접 열람으로 호수·쪽수·내수면 포함 기준 교차검증 후 열람 상태 갱신

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-116_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-116"
  target_doc: "DE_14-territory"
  github_path: "germany/14-territory.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
