---
issue_id: "ISSUE-160"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-17"
related_doc: "FR_02-other-armored-vehicles"
github_path: "france/02-other-armored-vehicles.md"
canonical_md_path: "content/track_b_countries/france/02-other-armored-vehicles.md"
supplement_target_path: "content/supplements/track_b/ISSUE-160_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-160] SHD(S6)·Vauvillier(S1)·Danjou(S2) 프랑스 본토 비전차 기갑차량 생산·배치량 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-160`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-17
- **원본 문서 경로:** `content/track_b_countries/france/02-other-armored-vehicles.md`
- **관련 문서/파트:** `FR_02-other-armored-vehicles`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Panhard 178(1940-06 완성 527~551대 vs 점령기·전후 178B 혼기 729~1,100대+), Renault UE/UE2(5,100~5,168대 제조사별 분배), Lorraine 37L(432 vs 480대), Laffly W15 TCC(70대 포대별 전과 28 vs 40대+) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
SHD Vincennes(GR 7 N/GR 34 N) 원문 생산·인수 장부 및 Vauvillier·Danjou 원문 표 직접 열람 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-160]
1. 대상 정본 문서: FR_02-other-armored-vehicles (france/02-other-armored-vehicles.md)
2. 검증 주제: SHD(S6)·Vauvillier(S1)·Danjou(S2) 프랑스 본토 비전차 기갑차량 생산·배치량 1차 대조
3. 미해결/불일치 쟁점:
Panhard 178(1940-06 완성 527~551대 vs 점령기·전후 178B 혼기 729~1,100대+), Renault UE/UE2(5,100~5,168대 제조사별 분배), Lorraine 37L(432 vs 480대), Laffly W15 TCC(70대 포대별 전과 28 vs 40대+) 편차 확인
4. 권장 검증 방법 및 1차 사료:
SHD Vincennes(GR 7 N/GR 34 N) 원문 생산·인수 장부 및 Vauvillier·Danjou 원문 표 직접 열람 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-160_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-160"
  target_doc: "FR_02-other-armored-vehicles"
  github_path: "france/02-other-armored-vehicles.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
