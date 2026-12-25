---
issue_id: "ISSUE-316"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_04-aircraft_part3"
github_path: "united-kingdom/04-aircraft.md"
canonical_md_path: "content/track_b_countries/united-kingdom/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-316_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-316] 영국 본토 순수 전시 항공기 생산량·Seafire/Sea Hurricane 중복·미국 공여 총량 및 RAF·영연방 총 전사자 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-316`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/04-aircraft.md`
- **관련 문서/파트:** `GB_04-aircraft_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
영국 본토 전시 생산(131,549 vs 영연방 합산 ~151,000대+·글라이더 포함 여부), Seafire(2,408~2,556대)/Sea Hurricane(~800대) 신조·개조 중복, 미국제 수령(현금구매+랜드리스 26,000~29,000대), RAF 단독 전사(70,253명) 대 영연방·FAA 중복 제거 합산(10~11만 명+) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
자치령 생산·개조 중복·Cash-and-Carry 분리 및 영연방 파견 승무원 중복 제거 기준 차이. TNA Kew AVIA 10/AIR 22·Postan(P3-S2)·Sturtivant(P3-S3) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-316]
1. 대상 정본 문서: GB_04-aircraft_part3 (united-kingdom/04-aircraft.md)
2. 검증 주제: 영국 본토 순수 전시 항공기 생산량·Seafire/Sea Hurricane 중복·미국 공여 총량 및 RAF·영연방 총 전사자 1차 대조
3. 미해결/불일치 쟁점:
영국 본토 전시 생산(131,549 vs 영연방 합산 ~151,000대+·글라이더 포함 여부), Seafire(2,408~2,556대)/Sea Hurricane(~800대) 신조·개조 중복, 미국제 수령(현금구매+랜드리스 26,000~29,000대), RAF 단독 전사(70,253명) 대 영연방·FAA 중복 제거 합산(10~11만 명+) 편차 확인
4. 권장 검증 방법 및 1차 사료:
자치령 생산·개조 중복·Cash-and-Carry 분리 및 영연방 파견 승무원 중복 제거 기준 차이. TNA Kew AVIA 10/AIR 22·Postan(P3-S2)·Sturtivant(P3-S3) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-316_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-316"
  target_doc: "GB_04-aircraft_part3"
  github_path: "united-kingdom/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
