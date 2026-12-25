---
issue_id: "ISSUE-867"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-25"
related_doc: "SU_01-tanks_part4"
github_path: "soviet-union/01-tanks.md"
canonical_md_path: "content/track_b_countries/soviet-union/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-867_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-867] 소련 전시 총생산(102,000 vs 105,800 vs 119,000)·SAU 총생산(21,000~22,500 vs 24,500~26,300)·랜드리스 선적/도착(12,700 vs 10,450~11,900) 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-867`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-25
- **원본 문서 경로:** `content/track_b_countries/soviet-union/01-tanks.md`
- **관련 문서/파트:** `SU_01-tanks_part4`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
소련 전시 총생산량(102,000 vs 105,800 vs 119,000대), SAU 총생산(전시 21,000~22,500 vs 연말 누적 24,500~26,300대: SU-76M·SU-100·ISU-152 마감 기준 통일), 랜드리스 전차 선적 대 도착(12,460~12,700 vs 10,450~11,900대) 세부 선단별 격침 내역 대조

## 3. 원인 분석 및 권장 검증 방법
TsAMO(Krivosheev)·NKTPT(Svirin)·미/영 랜드리스 공식 선적 원장 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-867]
1. 대상 정본 문서: SU_01-tanks_part4 (soviet-union/01-tanks.md)
2. 검증 주제: 소련 전시 총생산(102,000 vs 105,800 vs 119,000)·SAU 총생산(21,000~22,500 vs 24,500~26,300)·랜드리스 선적/도착(12,700 vs 10,450~11,900) 대조
3. 미해결/불일치 쟁점:
소련 전시 총생산량(102,000 vs 105,800 vs 119,000대), SAU 총생산(전시 21,000~22,500 vs 연말 누적 24,500~26,300대: SU-76M·SU-100·ISU-152 마감 기준 통일), 랜드리스 전차 선적 대 도착(12,460~12,700 vs 10,450~11,900대) 세부 선단별 격침 내역 대조
4. 권장 검증 방법 및 1차 사료:
TsAMO(Krivosheev)·NKTPT(Svirin)·미/영 랜드리스 공식 선적 원장 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-867_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-867"
  target_doc: "SU_01-tanks_part4"
  github_path: "soviet-union/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
