---
issue_id: "ISSUE-169"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-18"
related_doc: "FR_03-naval-vessels_part2"
github_path: "france/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/france/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-169_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-169] 프랑스 잠수함 1939-09 취역 77척·전시 손실(50 vs 59척), Rubis 전과 및 Surcouf 실종 원인 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-169`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-18
- **원본 문서 경로:** `content/track_b_countries/france/03-naval-vessels.md`
- **관련 문서/파트:** `FR_03-naval-vessels_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Redoutable급 31척 건조(전전 사고 2척 제외 1939-09 현역 29척) 포함 전시 손실 50 vs 59척 편차, Rubis(22 vs 28회 출격, 격침 14~15 vs 22척, ~21,000 GRT), Surcouf(1942-02-18 실종 — Thompson Lykes 충돌설 vs 오폭설) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
SHD Marine·Claude Huan(P2-S2)·Auphan & Mordal/Masson(P2-S5) 원문 통계 및 사고조사기록 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-169]
1. 대상 정본 문서: FR_03-naval-vessels_part2 (france/03-naval-vessels.md)
2. 검증 주제: 프랑스 잠수함 1939-09 취역 77척·전시 손실(50 vs 59척), Rubis 전과 및 Surcouf 실종 원인 1차 대조
3. 미해결/불일치 쟁점:
Redoutable급 31척 건조(전전 사고 2척 제외 1939-09 현역 29척) 포함 전시 손실 50 vs 59척 편차, Rubis(22 vs 28회 출격, 격침 14~15 vs 22척, ~21,000 GRT), Surcouf(1942-02-18 실종 — Thompson Lykes 충돌설 vs 오폭설) 편차 확인
4. 권장 검증 방법 및 1차 사료:
SHD Marine·Claude Huan(P2-S2)·Auphan & Mordal/Masson(P2-S5) 원문 통계 및 사고조사기록 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-169_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-169"
  target_doc: "FR_03-naval-vessels_part2"
  github_path: "france/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
