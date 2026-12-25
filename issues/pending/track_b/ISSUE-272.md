---
issue_id: "ISSUE-272"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "FR_20-army-doctrine"
github_path: "france/20-army-doctrine.md"
canonical_md_path: "content/track_b_countries/france/20-army-doctrine.md"
supplement_target_path: "content/supplements/track_b/ISSUE-272_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-272] 1940년 5~6월 프랑스 육군 전사자 집계(약 5.8~6.5만 vs 9만 명) 및 안뉘·베이강 방어선 독일군 전차 손실 수치 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-272`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/20-army-doctrine.md`
- **관련 문서/파트:** `FR_20-army-doctrine`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
전통 전후 추산 전사 약 90,000~92,000명(S6·구 문헌) vs 최신 SHD 개인 신원 DB 재검증 약 58,000~65,000명대(S8); 안뉘 기갑전 독일 전차 손실 약 160대 내외(완파 vs 수리가능 손상 편차)

## 3. 원인 분석 및 권장 검증 방법
직접 전사자 대 부상 사망·실종·처형 피해 합산 기준 및 완파/경손상 판정 기준 차이. SHD 원문 DB 및 Frieser(S5)·Doughty(S4) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-272]
1. 대상 정본 문서: FR_20-army-doctrine (france/20-army-doctrine.md)
2. 검증 주제: 1940년 5~6월 프랑스 육군 전사자 집계(약 5.8~6.5만 vs 9만 명) 및 안뉘·베이강 방어선 독일군 전차 손실 수치 대조
3. 미해결/불일치 쟁점:
전통 전후 추산 전사 약 90,000~92,000명(S6·구 문헌) vs 최신 SHD 개인 신원 DB 재검증 약 58,000~65,000명대(S8); 안뉘 기갑전 독일 전차 손실 약 160대 내외(완파 vs 수리가능 손상 편차)
4. 권장 검증 방법 및 1차 사료:
직접 전사자 대 부상 사망·실종·처형 피해 합산 기준 및 완파/경손상 판정 기준 차이. SHD 원문 DB 및 Frieser(S5)·Doughty(S4) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-272_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-272"
  target_doc: "FR_20-army-doctrine"
  github_path: "france/20-army-doctrine.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
