---
issue_id: "ISSUE-762"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-24"
related_doc: "IT_05-infantry-equipment_part2"
github_path: "italy/05-infantry-equipment.md"
canonical_md_path: "content/track_b_countries/italy/05-infantry-equipment.md"
supplement_target_path: "content/supplements/track_b/ISSUE-762_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-762] Breda 30/37·Fiat 14/35·박격포·47/32 EP/EPS 관통력 및 Solothurn S-18/1000 수령 대수 편차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-762`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-24
- **원본 문서 경로:** `content/track_b_countries/italy/05-infantry-equipment.md`
- **관련 문서/파트:** `IT_05-infantry-equipment_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Breda Mod. 30(3만 vs 4.5만 정+)·Breda Mod. 37(1~2만 정대)·Fiat-Revelli Mod. 1914/35 정확한 전시 생산/개조 대수; Brixia 45mm·81mm Mod. 35 총 생산 문수 및 81mm 경탄 사거리(4,050 vs 4,200 m); Cannone da 47/32 Mod. 35 총 생산량 및 EP(55~70 mm) vs EPS(90~115 mm) 성형작약탄 공식 시험 관통력 사표; Solothurn S-18/1000 실제 이탈리아 수령 대수(300~500 vs 1,000~1,200정+) 대조

## 3. 원인 분석 및 권장 검증 방법
USSME 1차 생산 대장·공식 사표(Tavole di tiro)·조병창 출고 기록 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-762]
1. 대상 정본 문서: IT_05-infantry-equipment_part2 (italy/05-infantry-equipment.md)
2. 검증 주제: Breda 30/37·Fiat 14/35·박격포·47/32 EP/EPS 관통력 및 Solothurn S-18/1000 수령 대수 편차 대조
3. 미해결/불일치 쟁점:
Breda Mod. 30(3만 vs 4.5만 정+)·Breda Mod. 37(1~2만 정대)·Fiat-Revelli Mod. 1914/35 정확한 전시 생산/개조 대수; Brixia 45mm·81mm Mod. 35 총 생산 문수 및 81mm 경탄 사거리(4,050 vs 4,200 m); Cannone da 47/32 Mod. 35 총 생산량 및 EP(55~70 mm) vs EPS(90~115 mm) 성형작약탄 공식 시험 관통력 사표; Solothurn S-18/1000 실제 이탈리아 수령 대수(300~500 vs 1,000~1,200정+) 대조
4. 권장 검증 방법 및 1차 사료:
USSME 1차 생산 대장·공식 사표(Tavole di tiro)·조병창 출고 기록 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-762_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-762"
  target_doc: "IT_05-infantry-equipment_part2"
  github_path: "italy/05-infantry-equipment.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
