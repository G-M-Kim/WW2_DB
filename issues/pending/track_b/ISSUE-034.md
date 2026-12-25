---
issue_id: "ISSUE-034"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_03-naval-vessels"
github_path: "germany/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/germany/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-034_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-034] 소형 특공잠수정(K-Verband) 생산량·승무원 손실률 및 실제 격침 전과 교차검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-034`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/03-naval-vessels.md`
- **관련 문서/파트:** `DE_03-naval-vessels`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Neger 약 200, Marder 약 300~500, Biber 약 324, Molch 약 363~393, Seehund 약 285척 취역; Seehund 실제 확인 격침 8~9척(약 1.7~1.8만 GRT) vs 당대 K-Verband 과대 보고 차이

## 3. 원인 분석 및 권장 검증 방법
1944~1945년 말기 분산 생산 기록 유실, 연습용 포함 여부 및 단독 야간 출격 미귀환에 따른 전과 미확인 편차. Paterson·Fock 및 BA-MA K-Verband 사료 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-034]
1. 대상 정본 문서: DE_03-naval-vessels (germany/03-naval-vessels.md)
2. 검증 주제: 소형 특공잠수정(K-Verband) 생산량·승무원 손실률 및 실제 격침 전과 교차검증
3. 미해결/불일치 쟁점:
Neger 약 200, Marder 약 300~500, Biber 약 324, Molch 약 363~393, Seehund 약 285척 취역; Seehund 실제 확인 격침 8~9척(약 1.7~1.8만 GRT) vs 당대 K-Verband 과대 보고 차이
4. 권장 검증 방법 및 1차 사료:
1944~1945년 말기 분산 생산 기록 유실, 연습용 포함 여부 및 단독 야간 출격 미귀환에 따른 전과 미확인 편차. Paterson·Fock 및 BA-MA K-Verband 사료 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-034_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-034"
  target_doc: "DE_03-naval-vessels"
  github_path: "germany/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
