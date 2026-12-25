---
issue_id: "ISSUE-581"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-21"
related_doc: "JP_01-tanks_part3"
github_path: "japan/01-tanks.md"
canonical_md_path: "content/track_b_countries/japan/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-581_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-581] 호니 I~III·호로·호리·분진포차 생산량, 일본 전시 총생산량 산입 기준 및 노획 M3 대수 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-581`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-21
- **원본 문서 경로:** `content/track_b_countries/japan/01-tanks.md`
- **관련 문서/파트:** `JP_01-tanks_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
호니 I(26)·II(54~62, 합산 80~124대)·III(31~41대), 호로(12~13 vs 25대), 호리(0대 vs 5대 착공설), 일본 총생산량(표준 6,400~6,515 vs 전시 4,500~4,800 vs 광의 ~7,400대), 노획 M3(15~20 vs 30+대) 편차

## 3. 원인 분석 및 권장 검증 방법
히타치/미쓰비시 공습·종전 문서 소각에 따른 발주 vs 완성 혼동, 탱켓·해군 내화정·개조차 포함 기준 차이 및 노획 완동 vs 파손 차량 집계 기준 차이 1차 사료 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-581]
1. 대상 정본 문서: JP_01-tanks_part3 (japan/01-tanks.md)
2. 검증 주제: 호니 I~III·호로·호리·분진포차 생산량, 일본 전시 총생산량 산입 기준 및 노획 M3 대수 대조
3. 미해결/불일치 쟁점:
호니 I(26)·II(54~62, 합산 80~124대)·III(31~41대), 호로(12~13 vs 25대), 호리(0대 vs 5대 착공설), 일본 총생산량(표준 6,400~6,515 vs 전시 4,500~4,800 vs 광의 ~7,400대), 노획 M3(15~20 vs 30+대) 편차
4. 권장 검증 방법 및 1차 사료:
히타치/미쓰비시 공습·종전 문서 소각에 따른 발주 vs 완성 혼동, 탱켓·해군 내화정·개조차 포함 기준 차이 및 노획 완동 vs 파손 차량 집계 기준 차이 1차 사료 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-581_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-581"
  target_doc: "JP_01-tanks_part3"
  github_path: "japan/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
