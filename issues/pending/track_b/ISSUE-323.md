---
issue_id: "ISSUE-323"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_05-infantry-equipment_part2"
github_path: "united-kingdom/05-infantry-equipment.md"
canonical_md_path: "content/track_b_countries/united-kingdom/05-infantry-equipment.md"
supplement_target_path: "content/supplements/track_b/ISSUE-323_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-323] 2·6·17파운더 견인포 대 전차포 분리 수량·Vickers 전시 신조량 및 Bren 7.92mm 분리 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-323`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/05-infantry-equipment.md`
- **관련 문서/파트:** `GB_05-infantry-equipment_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
QF 2·6·17파운더(통합 포신 12,000+/15,000+/15,000+ vs 순수 견인 대전차포 17pdr ~4,000문+ 분리), Vickers .303(1차 대전 재고 대 2차 대전 신조량), Bren(캐나다 Inglis 중국용 7.92mm ~4만 정+ 포함 시 38~40만 vs .303 단독 30~35만 정) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
병기성(Ministry of Supply) 포신 통합 집계 및 자치령 외국 계약분 합산 범위 차이. TNA Kew SUPP 4/WO 185·Postan(P2-S2)·Hogg(P2-S6) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-323]
1. 대상 정본 문서: GB_05-infantry-equipment_part2 (united-kingdom/05-infantry-equipment.md)
2. 검증 주제: 2·6·17파운더 견인포 대 전차포 분리 수량·Vickers 전시 신조량 및 Bren 7.92mm 분리 1차 대조
3. 미해결/불일치 쟁점:
QF 2·6·17파운더(통합 포신 12,000+/15,000+/15,000+ vs 순수 견인 대전차포 17pdr ~4,000문+ 분리), Vickers .303(1차 대전 재고 대 2차 대전 신조량), Bren(캐나다 Inglis 중국용 7.92mm ~4만 정+ 포함 시 38~40만 vs .303 단독 30~35만 정) 편차 확인
4. 권장 검증 방법 및 1차 사료:
병기성(Ministry of Supply) 포신 통합 집계 및 자치령 외국 계약분 합산 범위 차이. TNA Kew SUPP 4/WO 185·Postan(P2-S2)·Hogg(P2-S6) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-323_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-323"
  target_doc: "GB_05-infantry-equipment_part2"
  github_path: "united-kingdom/05-infantry-equipment.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
