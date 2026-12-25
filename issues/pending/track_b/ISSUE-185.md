---
issue_id: "ISSUE-185"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-18"
related_doc: "FR_04-aircraft_part3"
github_path: "france/04-aircraft.md"
canonical_md_path: "content/track_b_countries/france/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-185_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-185] 독일 점령기(1940~44) 프랑스 항공공장 강제생산 총량 및 1939~45 프랑스 항공전력 전체 생산·손실·공여 결산 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-185`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-18
- **원본 문서 경로:** `content/track_b_countries/france/04-aircraft.md`
- **관련 문서/파트:** `FR_04-aircraft_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
점령기 독일 납품 완제기 약 2,500~3,500+대(프랑스제·재생 포함 4,000대 추산·엔진 10,000+기), 1940-05~06 전투손실 560~650기 vs 총손실 800~900+기, 1940~45 연합국(영·미·소) 총 공여 약 2,000~2,500+기 집계 편차

## 3. 원인 분석 및 권장 검증 방법
독일 제식기 단독 vs 독일 발주 프랑스제·수리 재생 포함 기준, 철수 자폭/유기 기체 포함 기준, 순환 보충·훈련기·종전 직후 인도분 경계 차이. Chadeau(P3-S5)·SHD·BA-MA RL 3 원표 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-185]
1. 대상 정본 문서: FR_04-aircraft_part3 (france/04-aircraft.md)
2. 검증 주제: 독일 점령기(1940~44) 프랑스 항공공장 강제생산 총량 및 1939~45 프랑스 항공전력 전체 생산·손실·공여 결산 대조
3. 미해결/불일치 쟁점:
점령기 독일 납품 완제기 약 2,500~3,500+대(프랑스제·재생 포함 4,000대 추산·엔진 10,000+기), 1940-05~06 전투손실 560~650기 vs 총손실 800~900+기, 1940~45 연합국(영·미·소) 총 공여 약 2,000~2,500+기 집계 편차
4. 권장 검증 방법 및 1차 사료:
독일 제식기 단독 vs 독일 발주 프랑스제·수리 재생 포함 기준, 철수 자폭/유기 기체 포함 기준, 순환 보충·훈련기·종전 직후 인도분 경계 차이. Chadeau(P3-S5)·SHD·BA-MA RL 3 원표 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-185_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-185"
  target_doc: "FR_04-aircraft_part3"
  github_path: "france/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
