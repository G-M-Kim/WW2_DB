---
issue_id: "ISSUE-755"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-24"
related_doc: "IT_04-aircraft_part4"
github_path: "italy/04-aircraft.md"
canonical_md_path: "content/track_b_countries/italy/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-755_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-755] 이탈리아 전시 총 군용기 생산량, 독일 공여 Bf 109·연합군 공여 P-39 수량, ANR 격추 전과 및 공군 총 인명 손실 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-755`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-24
- **원본 문서 경로:** `content/track_b_countries/italy/04-aircraft.md`
- **관련 문서/파트:** `IT_04-aircraft_part4`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
이탈리아 전시 총 군용기 생산량(휴전 전 10,500~11,500 vs 종전 합산 12,000~13,500기); 독일 공여 Bf 109 G/K(RA+ANR 합산 350~400기+ vs 300기 미만); 연합군 공여 ICAF P-39(149 vs 170기); ANR 총 격추 전과(260여 기 교차검증); 이탈리아 공군 총 전사·실종자(9,500~11,000 vs 12,000~13,000명) 대조

## 3. 원인 분석 및 권장 검증 방법
USAM·UK TNA·NARA·Bundesarchiv 1차 사료 및 제작사·부대별 인도/손실 대장 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-755]
1. 대상 정본 문서: IT_04-aircraft_part4 (italy/04-aircraft.md)
2. 검증 주제: 이탈리아 전시 총 군용기 생산량, 독일 공여 Bf 109·연합군 공여 P-39 수량, ANR 격추 전과 및 공군 총 인명 손실 대조
3. 미해결/불일치 쟁점:
이탈리아 전시 총 군용기 생산량(휴전 전 10,500~11,500 vs 종전 합산 12,000~13,500기); 독일 공여 Bf 109 G/K(RA+ANR 합산 350~400기+ vs 300기 미만); 연합군 공여 ICAF P-39(149 vs 170기); ANR 총 격추 전과(260여 기 교차검증); 이탈리아 공군 총 전사·실종자(9,500~11,000 vs 12,000~13,000명) 대조
4. 권장 검증 방법 및 1차 사료:
USAM·UK TNA·NARA·Bundesarchiv 1차 사료 및 제작사·부대별 인도/손실 대장 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-755_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-755"
  target_doc: "IT_04-aircraft_part4"
  github_path: "italy/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
