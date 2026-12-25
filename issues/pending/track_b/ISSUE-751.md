---
issue_id: "ISSUE-751"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-24"
related_doc: "IT_04-aircraft_part3"
github_path: "italy/04-aircraft.md"
canonical_md_path: "content/track_b_countries/italy/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-751_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-751] IT_04-aircraft_part3 핵심 1차·공식 전사(USAM) 및 수상기·수송기·훈련기 전문서 원문 세부 페이지·ISBN 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-751`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-24
- **원본 문서 경로:** `content/track_b_countries/italy/04-aircraft.md`
- **관련 문서/파트:** `IT_04-aircraft_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
P3-S1(Thompson), P3-S3(Dimensione Cielo Vol. 7~9), P3-S4(Garello/Alegi CANT Z.501·Z.506·Z.511), P3-S6(SM.81·SM.82·G.12 Ali d'Italia), P3-S7(독일 루프트바페 접수 SM.82·P.108T 통계), P3-S8(USAM 1942년 SM.75 로마–도쿄 비행 공식 보고서), P3-S12(USAM 공식 인도 대장) 등 2차 인용·메타데이터 확인 상태

## 3. 원인 분석 및 권장 검증 방법
외부 아카이브·USAM 공식 간행물 및 항공 전문서 원문 직접 열람 후 세부 페이지·시리얼 번호·ISBN 확정 및 열람 상태 갱신 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-751]
1. 대상 정본 문서: IT_04-aircraft_part3 (italy/04-aircraft.md)
2. 검증 주제: IT_04-aircraft_part3 핵심 1차·공식 전사(USAM) 및 수상기·수송기·훈련기 전문서 원문 세부 페이지·ISBN 대조
3. 미해결/불일치 쟁점:
P3-S1(Thompson), P3-S3(Dimensione Cielo Vol. 7~9), P3-S4(Garello/Alegi CANT Z.501·Z.506·Z.511), P3-S6(SM.81·SM.82·G.12 Ali d'Italia), P3-S7(독일 루프트바페 접수 SM.82·P.108T 통계), P3-S8(USAM 1942년 SM.75 로마–도쿄 비행 공식 보고서), P3-S12(USAM 공식 인도 대장) 등 2차 인용·메타데이터 확인 상태
4. 권장 검증 방법 및 1차 사료:
외부 아카이브·USAM 공식 간행물 및 항공 전문서 원문 직접 열람 후 세부 페이지·시리얼 번호·ISBN 확정 및 열람 상태 갱신 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-751_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-751"
  target_doc: "IT_04-aircraft_part3"
  github_path: "italy/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
