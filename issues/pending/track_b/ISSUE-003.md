---
issue_id: "ISSUE-003"
track: "B"
status: "hold"
raw_status: "보류(사람/오프라인 검토 필요)"
issue_type: "검증 대기"
registered_date: "2026-12-15"
related_doc: "DE_01-tanks"
github_path: "germany/01-tanks.md"
canonical_md_path: "content/track_b_countries/germany/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-003_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-003] Pz.Kpfw. II 추축 동맹국 소수 공여 내역 확인

## 1. 기본 정보
- **이슈 ID:** `ISSUE-003`
- **상태:** `hold` (보류(사람/오프라인 검토 필요))
- **유형:** 검증 대기
- **등록일:** 2026-12-15
- **원본 문서 경로:** `content/track_b_countries/germany/01-tanks.md`
- **관련 문서/파트:** `DE_01-tanks`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
루마니아·불가리아·슬로바키아 등에 대한 Pz.Kpfw. II 소수 훈련·인도 내역의 1차 사료 교차검증 미완료

## 3. 원인 분석 및 권장 검증 방법
동맹국 인도 장부 및 2차 전문문헌(Panzer Tracts No. 2 시리즈) 원문 대조 필요 | [2026-12-20 1차 보완조사] 추축 동맹국 대량 정규 공여 주축(35(t)·38(t)·III/IV)과 Pz.Kpfw. II 소수 훈련·보충 인도 구분을 정본 표에 보강 완료. 슬로바키아·불가리아·루마니아 세부 인도 대수·일자는 BA-MA OKW/OKH 인도 장부 및 Panzer Tracts No. 2 원문 오프라인 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-003]
1. 대상 정본 문서: DE_01-tanks (germany/01-tanks.md)
2. 검증 주제: Pz.Kpfw. II 추축 동맹국 소수 공여 내역 확인
3. 미해결/불일치 쟁점:
루마니아·불가리아·슬로바키아 등에 대한 Pz.Kpfw. II 소수 훈련·인도 내역의 1차 사료 교차검증 미완료
4. 권장 검증 방법 및 1차 사료:
동맹국 인도 장부 및 2차 전문문헌(Panzer Tracts No. 2 시리즈) 원문 대조 필요 | [2026-12-20 1차 보완조사] 추축 동맹국 대량 정규 공여 주축(35(t)·38(t)·III/IV)과 Pz.Kpfw. II 소수 훈련·보충 인도 구분을 정본 표에 보강 완료. 슬로바키아·불가리아·루마니아 세부 인도 대수·일자는 BA-MA OKW/OKH 인도 장부 및 Panzer Tracts No. 2 원문 오프라인 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-003_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-003"
  target_doc: "DE_01-tanks"
  github_path: "germany/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
