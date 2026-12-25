---
issue_id: "ISSUE-959"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-25"
related_doc: "SU_15-resources"
github_path: "soviet-union/15-resources.md"
canonical_md_path: "content/track_b_countries/soviet-union/15-resources.md"
supplement_target_path: "content/supplements/track_b/ISSUE-959_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-959] 합성고무·크롬·텅스텐 연도별 국내 생산량·국가비축고 실물 잔고·랜드리스 알루미늄/항공유/총수송량 톤수 단위 불일치

## 1. 기본 정보
- **이슈 ID:** `ISSUE-959`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-25
- **원본 문서 경로:** `content/track_b_countries/soviet-union/15-resources.md`
- **관련 문서/파트:** `SU_15-resources`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
랜드리스 고옥탄 항공유 점유율(냉전기 15~20% vs 현대 40~57%, 배합원료 귀속 기준); 알루미늄 랜드리스(미국 단독 25.6만 vs 미·영·캐나다 합산 30.1~32.8만 톤, 숏톤/미터톤 혼용); 합성고무 1942~45 연도별 정확한 생산량 및 천연고무(10.3만 vs 합성 포함 12.3만 톤); 텅스텐 국내 정광(2~4천 톤) vs 금속 환산 및 중국 신장 전시 바터분; 1941.6.22 국가비축국(Госрезерв) 품목별 실물 잔고; 랜드리스 총수송량(선적 1,750만 vs 도착 1,650만 숏톤)

## 3. 원인 분석 및 권장 검증 방법
RGAE Fond 4372(고스플란)·국가비축국·НКВТ 원장 및 미국 NARA RG 169(FEA 보고서) 미터톤 통일 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-959]
1. 대상 정본 문서: SU_15-resources (soviet-union/15-resources.md)
2. 검증 주제: 합성고무·크롬·텅스텐 연도별 국내 생산량·국가비축고 실물 잔고·랜드리스 알루미늄/항공유/총수송량 톤수 단위 불일치
3. 미해결/불일치 쟁점:
랜드리스 고옥탄 항공유 점유율(냉전기 15~20% vs 현대 40~57%, 배합원료 귀속 기준); 알루미늄 랜드리스(미국 단독 25.6만 vs 미·영·캐나다 합산 30.1~32.8만 톤, 숏톤/미터톤 혼용); 합성고무 1942~45 연도별 정확한 생산량 및 천연고무(10.3만 vs 합성 포함 12.3만 톤); 텅스텐 국내 정광(2~4천 톤) vs 금속 환산 및 중국 신장 전시 바터분; 1941.6.22 국가비축국(Госрезерв) 품목별 실물 잔고; 랜드리스 총수송량(선적 1,750만 vs 도착 1,650만 숏톤)
4. 권장 검증 방법 및 1차 사료:
RGAE Fond 4372(고스플란)·국가비축국·НКВТ 원장 및 미국 NARA RG 169(FEA 보고서) 미터톤 통일 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-959_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-959"
  target_doc: "SU_15-resources"
  github_path: "soviet-union/15-resources.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
