---
issue_id: "ISSUE-001"
track: "B"
status: "hold"
raw_status: "보류(사람/오프라인 검토 필요)"
issue_type: "수치 불일치"
registered_date: "2026-12-15"
related_doc: "DE_01-tanks"
github_path: "germany/01-tanks.md"
canonical_md_path: "content/track_b_countries/germany/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-001_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-001] 경전차군(Pz.Kpfw. I/II/35(t)/38(t)) 세부 생산·편입량 차이

## 1. 기본 정보
- **이슈 ID:** `ISSUE-001`
- **상태:** `hold` (보류(사람/오프라인 검토 필요))
- **유형:** 수치 불일치
- **등록일:** 2026-12-15
- **원본 문서 경로:** `content/track_b_countries/germany/01-tanks.md`
- **관련 문서/파트:** `DE_01-tanks`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Pz.Kpfw. I 전투형 약 1,493대 vs 확장 1,574~2,000+대; Pz.Kpfw. II 전투형 약 1,856대 vs 차대 합산 2,000+대; 35(t) 독일군 편입 219 vs 244대; 38(t) 전투형 약 1,400~1,414대(Ausf. G 306~321대)

## 3. 원인 분석 및 권장 검증 방법
무포탑 훈련차·지휘전차·파생 자주포 전용 차체·슬로바키아 귀속분·스웨덴 징발분 집계 기준 차이. BA-MA Wa Prüf 6 월별 인수표 및 Panzer Tracts 원문 표 대조 필요 | [2026-12-20 1차 보완조사] Pz.I(전투형 1,493 vs 확장)·Pz.II(주력 1,856 vs J/L·전용차대)·35(t)(체코 298-슬로바키아 52-불가리아 매각 26≈독일 실질 219 vs 초기 접수 244)·38(t)(A~D 475+E~G/S 921~936) 산술·범위 구조 정본 보강. BA-MA Wa Prüf 6 월별 인수 원표 및 Panzer Tracts 인쇄 원문 직접 열람은 오프라인 검토 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-001]
1. 대상 정본 문서: DE_01-tanks (germany/01-tanks.md)
2. 검증 주제: 경전차군(Pz.Kpfw. I/II/35(t)/38(t)) 세부 생산·편입량 차이
3. 미해결/불일치 쟁점:
Pz.Kpfw. I 전투형 약 1,493대 vs 확장 1,574~2,000+대; Pz.Kpfw. II 전투형 약 1,856대 vs 차대 합산 2,000+대; 35(t) 독일군 편입 219 vs 244대; 38(t) 전투형 약 1,400~1,414대(Ausf. G 306~321대)
4. 권장 검증 방법 및 1차 사료:
무포탑 훈련차·지휘전차·파생 자주포 전용 차체·슬로바키아 귀속분·스웨덴 징발분 집계 기준 차이. BA-MA Wa Prüf 6 월별 인수표 및 Panzer Tracts 원문 표 대조 필요 | [2026-12-20 1차 보완조사] Pz.I(전투형 1,493 vs 확장)·Pz.II(주력 1,856 vs J/L·전용차대)·35(t)(체코 298-슬로바키아 52-불가리아 매각 26≈독일 실질 219 vs 초기 접수 244)·38(t)(A~D 475+E~G/S 921~936) 산술·범위 구조 정본 보강. BA-MA Wa Prüf 6 월별 인수 원표 및 Panzer Tracts 인쇄 원문 직접 열람은 오프라인 검토 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-001_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-001"
  target_doc: "DE_01-tanks"
  github_path: "germany/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
