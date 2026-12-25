---
issue_id: "ISSUE-017"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_02-other-armored-vehicles"
github_path: "germany/02-other-armored-vehicles.md"
canonical_md_path: "content/track_b_countries/germany/02-other-armored-vehicles.md"
supplement_target_path: "content/supplements/track_b/ISSUE-017_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-017] 장륜 정찰장갑차군(Sd.Kfz. 221~223, 260/261, 231~234, 263) 세부 생산량 및 6-Rad 집계 차이

## 1. 기본 정보
- **이슈 ID:** `ISSUE-017`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/02-other-armored-vehicles.md`
- **관련 문서/파트:** `DE_02-other-armored-vehicles`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
221 약 339~340대, 222 약 989~990대, 223 약 550~567대, 260/261 약 483~493대; 6-Rad 231/232 약 123대+263 약 28대(최신 연구) vs 구문헌 900~1,000+대 과대추정; 8-Rad 231/232 약 607대, 233 109 vs 119대; 234 계열 약 478~508대(234/1 200 vs 230대)

## 3. 원인 분석 및 권장 검증 방법
1930년대 3사 트럭 차대 혼용·모의장갑차 오인, 231/232 및 260/261 통합 인수 기재, 263→233 개조 10대 포함 여부, 1945년 초 말기 기록 유실 차이. BA-MA Wa Prüf 6 월별 인수표 및 Panzer Tracts No. 13~13-3 원문 표 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-017]
1. 대상 정본 문서: DE_02-other-armored-vehicles (germany/02-other-armored-vehicles.md)
2. 검증 주제: 장륜 정찰장갑차군(Sd.Kfz. 221~223, 260/261, 231~234, 263) 세부 생산량 및 6-Rad 집계 차이
3. 미해결/불일치 쟁점:
221 약 339~340대, 222 약 989~990대, 223 약 550~567대, 260/261 약 483~493대; 6-Rad 231/232 약 123대+263 약 28대(최신 연구) vs 구문헌 900~1,000+대 과대추정; 8-Rad 231/232 약 607대, 233 109 vs 119대; 234 계열 약 478~508대(234/1 200 vs 230대)
4. 권장 검증 방법 및 1차 사료:
1930년대 3사 트럭 차대 혼용·모의장갑차 오인, 231/232 및 260/261 통합 인수 기재, 263→233 개조 10대 포함 여부, 1945년 초 말기 기록 유실 차이. BA-MA Wa Prüf 6 월별 인수표 및 Panzer Tracts No. 13~13-3 원문 표 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-017_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-017"
  target_doc: "DE_02-other-armored-vehicles"
  github_path: "germany/02-other-armored-vehicles.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
