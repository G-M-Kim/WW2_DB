---
issue_id: "ISSUE-005"
track: "B"
status: "hold"
raw_status: "보류(사람/오프라인 검토 필요)"
issue_type: "수치 불일치"
registered_date: "2026-12-15"
related_doc: "DE_01-tanks"
github_path: "germany/01-tanks.md"
canonical_md_path: "content/track_b_countries/germany/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-005_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-005] 중형전차군(Pz.Kpfw. III/IV/V Panther) 세부 형별 생산량 및 쿠르스크 가동률 차이

## 1. 기본 정보
- **이슈 ID:** `ISSUE-005`
- **상태:** `hold` (보류(사람/오프라인 검토 필요))
- **유형:** 수치 불일치
- **등록일:** 2026-12-15
- **원본 문서 경로:** `content/track_b_countries/germany/01-tanks.md`
- **관련 문서/파트:** `DE_01-tanks`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Pz.Kpfw. III 총합 약 5,774대(Ausf. H 286~308대, N 663~700대); Pz.Kpfw. IV 총합 약 8,519~8,553대(F2/G 경계 및 J 말기 1,758~1,900대); Panther 총합 약 5,976~6,000대(D 842~850, A 2,000~2,200, G 2,950~3,126대); 쿠르스크 초기 Panther 가동률 일자별 10~40대 편차

## 3. 원인 분석 및 권장 검증 방법
개장·지휘·구난 파생형 포함 여부, 형별 혼류 생산 전환기 경계, 1945년 말기 기록 유실, 단기 야전수리 vs 완파 집계 기준 차이. BA-MA Wa Prüf 6 월별 인수표 및 Panzer Tracts No. 3~5·Jentz 원문 대조 필요 | [2026-12-21 1차 보완조사] 표 5.1~5.3 형별 산술 합산 구조(Pz.III 신규 5,674~5,696·N개장 37·지휘차 포함 약 5,774 / Pz.IV 8,519~8,553·말기 추정 8,695 / Panther 범위 합산 5,792~6,176·중간 5,995) 및 쿠르스크 제51·52전차대대 일일 보고(완파 vs 단기 야전정비) 기준 차이 정본 보강 완료. BA-MA Wa Prüf 6 월별 인수 원표 및 Panzer Tracts No. 3~5·S8 인쇄 원문 직접 대조는 오프라인 검토 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-005]
1. 대상 정본 문서: DE_01-tanks (germany/01-tanks.md)
2. 검증 주제: 중형전차군(Pz.Kpfw. III/IV/V Panther) 세부 형별 생산량 및 쿠르스크 가동률 차이
3. 미해결/불일치 쟁점:
Pz.Kpfw. III 총합 약 5,774대(Ausf. H 286~308대, N 663~700대); Pz.Kpfw. IV 총합 약 8,519~8,553대(F2/G 경계 및 J 말기 1,758~1,900대); Panther 총합 약 5,976~6,000대(D 842~850, A 2,000~2,200, G 2,950~3,126대); 쿠르스크 초기 Panther 가동률 일자별 10~40대 편차
4. 권장 검증 방법 및 1차 사료:
개장·지휘·구난 파생형 포함 여부, 형별 혼류 생산 전환기 경계, 1945년 말기 기록 유실, 단기 야전수리 vs 완파 집계 기준 차이. BA-MA Wa Prüf 6 월별 인수표 및 Panzer Tracts No. 3~5·Jentz 원문 대조 필요 | [2026-12-21 1차 보완조사] 표 5.1~5.3 형별 산술 합산 구조(Pz.III 신규 5,674~5,696·N개장 37·지휘차 포함 약 5,774 / Pz.IV 8,519~8,553·말기 추정 8,695 / Panther 범위 합산 5,792~6,176·중간 5,995) 및 쿠르스크 제51·52전차대대 일일 보고(완파 vs 단기 야전정비) 기준 차이 정본 보강 완료. BA-MA Wa Prüf 6 월별 인수 원표 및 Panzer Tracts No. 3~5·S8 인쇄 원문 직접 대조는 오프라인 검토 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-005_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-005"
  target_doc: "DE_01-tanks"
  github_path: "germany/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
