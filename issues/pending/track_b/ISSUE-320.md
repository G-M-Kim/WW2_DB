---
issue_id: "ISSUE-320"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_05-infantry-equipment_part1"
github_path: "united-kingdom/05-infantry-equipment.md"
canonical_md_path: "content/track_b_countries/united-kingdom/05-infantry-equipment.md"
supplement_target_path: "content/supplements/track_b/ISSUE-320_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-320] Sten 총생산(375~450만 정)·No. 4/No. 5 전시 완성량 및 Welrod 생산량(2,800 vs 14,000정) 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-320`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/05-infantry-equipment.md`
- **관련 문서/파트:** `GB_05-infantry-equipment_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Sten 기관단총(보수 375~400만 vs 광의 450~460만 정), No. 4(전시 410~500만 정+)·No. 5(총 251,136정 중 1945-08 이전 완성량), Welrod 소음권총(전시 BSA 1차 ~2,800정 vs 전후 포함 추계 14,000정) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
분산 하청 예비부품·캐나다/뉴질랜드 합산, 종전 후 생산분 절단선, SOE 기밀 조달 기록 유실 차이. TNA Kew SUPP 4/WO 185·Postan(P1-S2)·Skennerton(P1-S4)·Laidler(P1-S5) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-320]
1. 대상 정본 문서: GB_05-infantry-equipment_part1 (united-kingdom/05-infantry-equipment.md)
2. 검증 주제: Sten 총생산(375~450만 정)·No. 4/No. 5 전시 완성량 및 Welrod 생산량(2,800 vs 14,000정) 1차 대조
3. 미해결/불일치 쟁점:
Sten 기관단총(보수 375~400만 vs 광의 450~460만 정), No. 4(전시 410~500만 정+)·No. 5(총 251,136정 중 1945-08 이전 완성량), Welrod 소음권총(전시 BSA 1차 ~2,800정 vs 전후 포함 추계 14,000정) 편차 확인
4. 권장 검증 방법 및 1차 사료:
분산 하청 예비부품·캐나다/뉴질랜드 합산, 종전 후 생산분 절단선, SOE 기밀 조달 기록 유실 차이. TNA Kew SUPP 4/WO 185·Postan(P1-S2)·Skennerton(P1-S4)·Laidler(P1-S5) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-320_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-320"
  target_doc: "GB_05-infantry-equipment_part1"
  github_path: "united-kingdom/05-infantry-equipment.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
