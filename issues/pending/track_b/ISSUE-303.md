---
issue_id: "ISSUE-303"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_03-naval-vessels_part2"
github_path: "united-kingdom/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/united-kingdom/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-303_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-303] 영국·영연방 순양함·구축함 전시 총 손실 및 C급 후기형·Battle급·Tribal급 전시 취역 척수 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-303`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/03-naval-vessels.md`
- **관련 문서/파트:** `GB_03-naval-vessels_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
순양함 손실(29 vs 33척), 구축함 손실(142 vs 153척), A~I급(81 vs 징발 8척 포함 89척), C급 후기형(전시 취역 15~18 vs 총 32척), Battle급(전시 6~7 vs 총 26척), Tribal급(전시 23 vs 총 27척) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
영연방(RAN·RCN·RNZN)·망명국 대여함 귀속 기준, 방파제 자침/대파 폐기 포함 여부 및 1945-08-15 VJ-Day 취역 절단선 차이. TNA Kew ADM 186/234·Roskill(P2-S4)·Lenton(P2-S5) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-303]
1. 대상 정본 문서: GB_03-naval-vessels_part2 (united-kingdom/03-naval-vessels.md)
2. 검증 주제: 영국·영연방 순양함·구축함 전시 총 손실 및 C급 후기형·Battle급·Tribal급 전시 취역 척수 1차 대조
3. 미해결/불일치 쟁점:
순양함 손실(29 vs 33척), 구축함 손실(142 vs 153척), A~I급(81 vs 징발 8척 포함 89척), C급 후기형(전시 취역 15~18 vs 총 32척), Battle급(전시 6~7 vs 총 26척), Tribal급(전시 23 vs 총 27척) 편차 확인
4. 권장 검증 방법 및 1차 사료:
영연방(RAN·RCN·RNZN)·망명국 대여함 귀속 기준, 방파제 자침/대파 폐기 포함 여부 및 1945-08-15 VJ-Day 취역 절단선 차이. TNA Kew ADM 186/234·Roskill(P2-S4)·Lenton(P2-S5) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-303_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-303"
  target_doc: "GB_03-naval-vessels_part2"
  github_path: "united-kingdom/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
