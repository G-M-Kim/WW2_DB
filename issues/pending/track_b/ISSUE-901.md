---
issue_id: "ISSUE-901"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-25"
related_doc: "SU_05-infantry-equipment_part1"
github_path: "soviet-union/05-infantry-equipment.md"
canonical_md_path: "content/track_b_countries/soviet-union/05-infantry-equipment.md"
supplement_target_path: "content/supplements/track_b/ISSUE-901_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-901] 모신나강(1,080~1,180만 vs 1,740만+)·AVS-36(3.4만 vs 6.58만)·SVT-40·PPSh-41·PPS-43(100만 vs 200만)·저격형 생산량 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-901`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-25
- **원본 문서 경로:** `content/track_b_countries/soviet-union/05-infantry-equipment.md`
- **관련 문서/파트:** `SU_05-infantry-equipment_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
모신나강 전시(1,080~1,180만) vs 누적(1,740만+), AVS-36(34,000 vs 65,800정), SVT-38/40(160만 vs 175만 정), PPSh-41(전시 500~540만 vs 총 600만 정), PPS-42/43(전시 ~100만 vs 총 ~200만 정), 저격소총(33만 vs 42.8만 정) 조병창별 연도 출고 원표 대조

## 3. 원인 분석 및 권장 검증 방법
툴라·이젭스크·제367공장 NKV 출고 원장 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-901]
1. 대상 정본 문서: SU_05-infantry-equipment_part1 (soviet-union/05-infantry-equipment.md)
2. 검증 주제: 모신나강(1,080~1,180만 vs 1,740만+)·AVS-36(3.4만 vs 6.58만)·SVT-40·PPSh-41·PPS-43(100만 vs 200만)·저격형 생산량 대조
3. 미해결/불일치 쟁점:
모신나강 전시(1,080~1,180만) vs 누적(1,740만+), AVS-36(34,000 vs 65,800정), SVT-38/40(160만 vs 175만 정), PPSh-41(전시 500~540만 vs 총 600만 정), PPS-42/43(전시 ~100만 vs 총 ~200만 정), 저격소총(33만 vs 42.8만 정) 조병창별 연도 출고 원표 대조
4. 권장 검증 방법 및 1차 사료:
툴라·이젭스크·제367공장 NKV 출고 원장 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-901_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-901"
  target_doc: "SU_05-infantry-equipment_part1"
  github_path: "soviet-union/05-infantry-equipment.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
