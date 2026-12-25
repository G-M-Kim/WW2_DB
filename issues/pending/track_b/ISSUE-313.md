---
issue_id: "ISSUE-313"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_04-aircraft_part2"
github_path: "united-kingdom/04-aircraft.md"
canonical_md_path: "content/track_b_countries/united-kingdom/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-313_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-313] Blenheim 변형별 생산·Lancaster/Halifax 전시 완성량·폭격기사령부 전사자 및 해안사령부 U-Boot 격침 수 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-313`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/04-aircraft.md`
- **관련 문서/파트:** `GB_04-aircraft_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Blenheim 영국 본토 4,422대(Mk IV 1,930 vs 3,307 오기 혼재, 캐나다 Bolingbroke 626 합산 ~5,048대), Lancaster 7,377·Halifax 6,176~6,178대 중 1945-08 이전 완성량, 폭격기사령부 전사자(작전 47,268 vs 훈련 포함 55,573명) 및 해안사령부 U-Boot 격침(200척+) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
개조분 이중 집계, 1945-08 종전 이후 계약 완공분, 훈련 사망자 합산 범위 차이. TNA Kew AIR 14/15/AVIA 10·Webster & Frankland(P2-S2)·Middlebrook(P2-S5) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-313]
1. 대상 정본 문서: GB_04-aircraft_part2 (united-kingdom/04-aircraft.md)
2. 검증 주제: Blenheim 변형별 생산·Lancaster/Halifax 전시 완성량·폭격기사령부 전사자 및 해안사령부 U-Boot 격침 수 1차 대조
3. 미해결/불일치 쟁점:
Blenheim 영국 본토 4,422대(Mk IV 1,930 vs 3,307 오기 혼재, 캐나다 Bolingbroke 626 합산 ~5,048대), Lancaster 7,377·Halifax 6,176~6,178대 중 1945-08 이전 완성량, 폭격기사령부 전사자(작전 47,268 vs 훈련 포함 55,573명) 및 해안사령부 U-Boot 격침(200척+) 편차 확인
4. 권장 검증 방법 및 1차 사료:
개조분 이중 집계, 1945-08 종전 이후 계약 완공분, 훈련 사망자 합산 범위 차이. TNA Kew AIR 14/15/AVIA 10·Webster & Frankland(P2-S2)·Middlebrook(P2-S5) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-313_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-313"
  target_doc: "GB_04-aircraft_part2"
  github_path: "united-kingdom/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
