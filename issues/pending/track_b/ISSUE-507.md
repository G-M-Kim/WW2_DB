---
issue_id: "ISSUE-507"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-20"
related_doc: "US_08-political-personnel_part2"
github_path: "united-states/08-political-personnel.md"
canonical_md_path: "content/track_b_countries/united-states/08-political-personnel.md"
supplement_target_path: "content/supplements/track_b/ISSUE-507_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-507] AFC 실질 회원 수·브레킨리지 롱 비자 통계·1943 탄광파업·1944 해외 장병 투표·1988 배상 수령자 편차

## 1. 기본 정보
- **이슈 ID:** `ISSUE-507`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/08-political-personnel.md`
- **관련 문서/파트:** `US_08-political-personnel_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
AFC 25~40만(실질) vs 80만 명(등록), 브레킨리지 롱 1943 증언 58만 명 vs 실질 난민 20~25만 명·미사용 쿼터 90%, 1943 UMW 파업 35~53만 명, 1944 해외 장병 유효 우편투표 270~340만 표, 1988 시민자유법 생존 수령자 82,219명 vs 총 억류 12만 명

## 3. 원인 분석 및 권장 검증 방법
집계 범위(서명자 vs 회비 납부, 비이민 비자 중복, 발송 vs 유효 개표, 1988년 시점 생존자) 차이를 1차 원문 통계표(P2-S1~S7) 직접 대조로 확정 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-507]
1. 대상 정본 문서: US_08-political-personnel_part2 (united-states/08-political-personnel.md)
2. 검증 주제: AFC 실질 회원 수·브레킨리지 롱 비자 통계·1943 탄광파업·1944 해외 장병 투표·1988 배상 수령자 편차
3. 미해결/불일치 쟁점:
AFC 25~40만(실질) vs 80만 명(등록), 브레킨리지 롱 1943 증언 58만 명 vs 실질 난민 20~25만 명·미사용 쿼터 90%, 1943 UMW 파업 35~53만 명, 1944 해외 장병 유효 우편투표 270~340만 표, 1988 시민자유법 생존 수령자 82,219명 vs 총 억류 12만 명
4. 권장 검증 방법 및 1차 사료:
집계 범위(서명자 vs 회비 납부, 비이민 비자 중복, 발송 vs 유효 개표, 1988년 시점 생존자) 차이를 1차 원문 통계표(P2-S1~S7) 직접 대조로 확정 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-507_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-507"
  target_doc: "US_08-political-personnel_part2"
  github_path: "united-states/08-political-personnel.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
