---
issue_id: "ISSUE-965"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-25"
related_doc: "SU_17-industrial-centers-end"
github_path: "soviet-union/17-industrial-centers-end.md"
canonical_md_path: "content/track_b_countries/soviet-union/17-industrial-centers-end.md"
supplement_target_path: "content/supplements/track_b/ISSUE-965_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-965] SU-IND-15·16 1945-05 null 정량 보강 및 SU-IND-01~14 1945-05 잔존 생산능력(%)·고용·독일/만주 배상 반출액 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-965`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-25
- **원본 문서 경로:** `content/track_b_countries/soviet-union/17-industrial-centers-end.md`
- **관련 문서/파트:** `SU_17-industrial-centers-end`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
SU-IND-15(몰로톱스크·노릴스크·보르쿠타 1945-05 순수 조업 vs NKVD 굴라그 인원 20%+ 괴리 → null); SU-IND-16(리가·탈린·리보프 1945-05 확정 공업 센서스 미집계 → null); SU-IND-03(돈바스 석탄 40% vs 철강 15~25% vs 드네프로게스 0%); SU-IND-09(중부 볼가 평균 3~3.5배 vs 쿠이비셰프 단독 5배+); 독일 SBZ·만주 배상 설비 평가액(소련 신고 vs 미국 폴리 조사단) 대조

## 3. 원인 분석 및 권장 검증 방법
RGAE Fond 4372·1562 1945년 지역별 공업 결산 원장 및 GARF ЧГК 피해 집계 원장 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-965]
1. 대상 정본 문서: SU_17-industrial-centers-end (soviet-union/17-industrial-centers-end.md)
2. 검증 주제: SU-IND-15·16 1945-05 null 정량 보강 및 SU-IND-01~14 1945-05 잔존 생산능력(%)·고용·독일/만주 배상 반출액 대조
3. 미해결/불일치 쟁점:
SU-IND-15(몰로톱스크·노릴스크·보르쿠타 1945-05 순수 조업 vs NKVD 굴라그 인원 20%+ 괴리 → null); SU-IND-16(리가·탈린·리보프 1945-05 확정 공업 센서스 미집계 → null); SU-IND-03(돈바스 석탄 40% vs 철강 15~25% vs 드네프로게스 0%); SU-IND-09(중부 볼가 평균 3~3.5배 vs 쿠이비셰프 단독 5배+); 독일 SBZ·만주 배상 설비 평가액(소련 신고 vs 미국 폴리 조사단) 대조
4. 권장 검증 방법 및 1차 사료:
RGAE Fond 4372·1562 1945년 지역별 공업 결산 원장 및 GARF ЧГК 피해 집계 원장 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-965_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-965"
  target_doc: "SU_17-industrial-centers-end"
  github_path: "soviet-union/17-industrial-centers-end.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
