---
issue_id: "ISSUE-333"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_06-essential-technology_part2"
github_path: "united-kingdom/06-essential-technology.md"
canonical_md_path: "content/track_b_countries/united-kingdom/06-essential-technology.md"
supplement_target_path: "content/supplements/track_b/ISSUE-333_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-333] 롤스로이스 멀린 순수 전시 생산량·헤지호그/스퀴드 대잠 격침 판정 및 Grand Slam 실전 투하 발수 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-333`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/06-essential-technology.md`
- **관련 문서/파트:** `GB_06-essential-technology_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
멀린 총생산(전시 149,000~160,000 vs 전후 포함 168,040대, 미국 패커드 55,523대 포함), 헤지호그(대서양 U-Boot ~47척 vs 태평양 미 해군 합산 50척+)·스퀴드(50회 공격 17척/34% vs 16~18척 편차), Grand Slam 실전 투하(41 vs 42발) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
전후 민간/군용 생산분·미 해군 태평양 전과 합산 및 비상투기 1발 산입 기준 차이. TNA Kew AVIA 15/ADM 259·Hooker(P2-S3)·Hackmann(P2-S5) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-333]
1. 대상 정본 문서: GB_06-essential-technology_part2 (united-kingdom/06-essential-technology.md)
2. 검증 주제: 롤스로이스 멀린 순수 전시 생산량·헤지호그/스퀴드 대잠 격침 판정 및 Grand Slam 실전 투하 발수 1차 대조
3. 미해결/불일치 쟁점:
멀린 총생산(전시 149,000~160,000 vs 전후 포함 168,040대, 미국 패커드 55,523대 포함), 헤지호그(대서양 U-Boot ~47척 vs 태평양 미 해군 합산 50척+)·스퀴드(50회 공격 17척/34% vs 16~18척 편차), Grand Slam 실전 투하(41 vs 42발) 편차 확인
4. 권장 검증 방법 및 1차 사료:
전후 민간/군용 생산분·미 해군 태평양 전과 합산 및 비상투기 1발 산입 기준 차이. TNA Kew AVIA 15/ADM 259·Hooker(P2-S3)·Hackmann(P2-S5) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-333_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-333"
  target_doc: "GB_06-essential-technology_part2"
  github_path: "united-kingdom/06-essential-technology.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
