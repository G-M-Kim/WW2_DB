---
issue_id: "ISSUE-293"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_02-other-armored-vehicles_part1"
github_path: "united-kingdom/02-other-armored-vehicles.md"
canonical_md_path: "content/track_b_countries/united-kingdom/02-other-armored-vehicles.md"
supplement_target_path: "content/supplements/track_b/ISSUE-293_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-293] 영국·영연방 장륜 정찰차·장갑차(Humber AC·Humber Scout Car·LRC·인도 ACV-IP) 세부 생산량 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-293`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/02-other-armored-vehicles.md`
- **관련 문서/파트:** `GB_02-other-armored-vehicles_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Humber Armoured Car(4,400~4,800 vs 5,200~5,400대), Humber Scout Car(4,102 vs 4,298대), Humber LRC(3,500 vs 3,600대), 인도 ACV-IP(4,500 vs 4,655대) 등 변형·개조분 합산 편차 확인

## 3. 원인 분석 및 권장 검증 방법
AA/지휘차 개조분, 1945 계약 취소분·RAF 직접 납품분 및 타타 철강/조립 인도 기준 차이. TNA Kew WO 194/SUPP 14·Postan(P1-S3)·영연방 대장 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-293]
1. 대상 정본 문서: GB_02-other-armored-vehicles_part1 (united-kingdom/02-other-armored-vehicles.md)
2. 검증 주제: 영국·영연방 장륜 정찰차·장갑차(Humber AC·Humber Scout Car·LRC·인도 ACV-IP) 세부 생산량 1차 대조
3. 미해결/불일치 쟁점:
Humber Armoured Car(4,400~4,800 vs 5,200~5,400대), Humber Scout Car(4,102 vs 4,298대), Humber LRC(3,500 vs 3,600대), 인도 ACV-IP(4,500 vs 4,655대) 등 변형·개조분 합산 편차 확인
4. 권장 검증 방법 및 1차 사료:
AA/지휘차 개조분, 1945 계약 취소분·RAF 직접 납품분 및 타타 철강/조립 인도 기준 차이. TNA Kew WO 194/SUPP 14·Postan(P1-S3)·영연방 대장 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-293_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-293"
  target_doc: "GB_02-other-armored-vehicles_part1"
  github_path: "united-kingdom/02-other-armored-vehicles.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
