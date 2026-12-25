---
issue_id: "ISSUE-968"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-25"
related_doc: "SU_18-air-bases-start"
github_path: "soviet-union/18-air-bases-start.md"
canonical_md_path: "content/track_b_countries/soviet-union/18-air-bases-start.md"
supplement_target_path: "content/supplements/track_b/ISSUE-968_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-968] SU-AIR-15(254개 신규 공사 비행장)·SU-AIR-16(내륙 예비망) null 정량 보강 및 1941-06-22 개전 첫날 손실·배치 기체 수 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-968`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-25
- **원본 문서 경로:** `content/track_b_countries/soviet-union/18-air-bases-start.md`
- **관련 문서/파트:** `SU_18-air-bases-start`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
SU-AIR-15(1941-06-22 기준 190~254개 신규 비행장 중 실제 완공·이착륙 가능 개소 수 19~40 vs 60+ 괴리 → null); SU-AIR-16(내륙 군관구 순수 군용 활주로·수용 정원 미확보 → null); 1941-06-22 개전 첫날 손실(소련 공식 ~1,200기 vs 독일 루프트바페 1,811기 주장); 서부 5개 군관구 배치 기체 수(작전 가용 7,133~7,700 vs 총보유 9,200~9,900기+)

## 3. 원인 분석 및 권장 검증 방법
TsAMO RF Fond 35(소련 공군본부 1941-06 비행장대장) 및 GARF Fond 9401(ГУАС НКВД 공정 보고서) 1차 사료 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-968]
1. 대상 정본 문서: SU_18-air-bases-start (soviet-union/18-air-bases-start.md)
2. 검증 주제: SU-AIR-15(254개 신규 공사 비행장)·SU-AIR-16(내륙 예비망) null 정량 보강 및 1941-06-22 개전 첫날 손실·배치 기체 수 대조
3. 미해결/불일치 쟁점:
SU-AIR-15(1941-06-22 기준 190~254개 신규 비행장 중 실제 완공·이착륙 가능 개소 수 19~40 vs 60+ 괴리 → null); SU-AIR-16(내륙 군관구 순수 군용 활주로·수용 정원 미확보 → null); 1941-06-22 개전 첫날 손실(소련 공식 ~1,200기 vs 독일 루프트바페 1,811기 주장); 서부 5개 군관구 배치 기체 수(작전 가용 7,133~7,700 vs 총보유 9,200~9,900기+)
4. 권장 검증 방법 및 1차 사료:
TsAMO RF Fond 35(소련 공군본부 1941-06 비행장대장) 및 GARF Fond 9401(ГУАС НКВД 공정 보고서) 1차 사료 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-968_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-968"
  target_doc: "SU_18-air-bases-start"
  github_path: "soviet-union/18-air-bases-start.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
