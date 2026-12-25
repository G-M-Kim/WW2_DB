---
issue_id: "ISSUE-286"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_01-tanks_part2"
github_path: "united-kingdom/01-tanks.md"
canonical_md_path: "content/track_b_countries/united-kingdom/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-286_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-286] 보병전차 소련 랜드리스 선적/도착 편차 및 Bishop·Achilles 최종 생산·개조 수치 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-286`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/01-tanks.md`
- **관련 문서/파트:** `GB_01-tanks_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
소련 공여 선적 vs 도착 편차: Valentine(3,782 vs 3,332대), Matilda II(1,084 vs 918대), Churchill(301~344 vs 253대); Bishop(100 vs 149대), Achilles 17pdr 개조(1,000 vs 1,100대), Priest/Ram Kangaroo 현지 개조 수량 편차 확인

## 3. 원인 분석 및 권장 검증 방법
북극해 호송선단 격침 손실·발주 취소분·REME 현지 개조 집계 시점 차이. TNA Kew(WO 194/SUPP 14)·소련 랜드리스 대장·Postan(P2-S3)·Hill(P2-S5) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-286]
1. 대상 정본 문서: GB_01-tanks_part2 (united-kingdom/01-tanks.md)
2. 검증 주제: 보병전차 소련 랜드리스 선적/도착 편차 및 Bishop·Achilles 최종 생산·개조 수치 1차 대조
3. 미해결/불일치 쟁점:
소련 공여 선적 vs 도착 편차: Valentine(3,782 vs 3,332대), Matilda II(1,084 vs 918대), Churchill(301~344 vs 253대); Bishop(100 vs 149대), Achilles 17pdr 개조(1,000 vs 1,100대), Priest/Ram Kangaroo 현지 개조 수량 편차 확인
4. 권장 검증 방법 및 1차 사료:
북극해 호송선단 격침 손실·발주 취소분·REME 현지 개조 집계 시점 차이. TNA Kew(WO 194/SUPP 14)·소련 랜드리스 대장·Postan(P2-S3)·Hill(P2-S5) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-286_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-286"
  target_doc: "GB_01-tanks_part2"
  github_path: "united-kingdom/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
