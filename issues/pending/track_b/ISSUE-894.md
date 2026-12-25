---
issue_id: "ISSUE-894"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-25"
related_doc: "SU_04-aircraft_part3"
github_path: "soviet-union/04-aircraft.md"
canonical_md_path: "content/track_b_countries/soviet-union/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-894_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-894] U-2/Po-2(33,000 vs 40,000)·Li-2 전시 출고(2,050~2,500 vs 4,937)·글라이더(776 vs 1,168)·MDR-6(27 vs 32) 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-894`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-25
- **원본 문서 경로:** `content/track_b_countries/soviet-union/04-aircraft.md`
- **관련 문서/파트:** `SU_04-aircraft_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
U-2/Po-2 총생산 및 전시 생산량(33,000 vs 40,000기 / 전시 ~13,000기+), Li-2 전시 출고량(2,050~2,500 vs 총 4,937기), A-7/G-11/KC-20 글라이더 실제 납품량(776 vs 1,168기), MDR-6(Che-2) 정확 생산량(27 vs 32기) 공장별 원표 대조

## 3. 원인 분석 및 권장 검증 방법
NKAP 공장별 출고 원장(제23·387·84·31·465공장) 및 Maslov·Gordon·Kazakov 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-894]
1. 대상 정본 문서: SU_04-aircraft_part3 (soviet-union/04-aircraft.md)
2. 검증 주제: U-2/Po-2(33,000 vs 40,000)·Li-2 전시 출고(2,050~2,500 vs 4,937)·글라이더(776 vs 1,168)·MDR-6(27 vs 32) 대조
3. 미해결/불일치 쟁점:
U-2/Po-2 총생산 및 전시 생산량(33,000 vs 40,000기 / 전시 ~13,000기+), Li-2 전시 출고량(2,050~2,500 vs 총 4,937기), A-7/G-11/KC-20 글라이더 실제 납품량(776 vs 1,168기), MDR-6(Che-2) 정확 생산량(27 vs 32기) 공장별 원표 대조
4. 권장 검증 방법 및 1차 사료:
NKAP 공장별 출고 원장(제23·387·84·31·465공장) 및 Maslov·Gordon·Kazakov 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-894_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-894"
  target_doc: "SU_04-aircraft_part3"
  github_path: "soviet-union/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
