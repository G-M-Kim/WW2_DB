---
issue_id: "ISSUE-576"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-21"
related_doc: "JP_01-tanks_part2"
github_path: "japan/01-tanks.md"
canonical_md_path: "content/track_b_countries/japan/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-576_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-576] 방위연구소 전사총서·미 육군 아베딘 보고서(NARA RG 156)·TM-E 30-480·하라 토미오 원문 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-576`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-21
- **원본 문서 경로:** `content/track_b_countries/japan/01-tanks.md`
- **관련 문서/파트:** `JP_01-tanks_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
제식 중형전차 6·시제 중형전차 4·해군 수륙양용/육군 도하 4개 기종군의 제원·연도별 생산량·47mm/75mm 관통 수치를 2차 인용·메타데이터 확인 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
방위연구소 전사총서 『陸軍軍戦備』(P2-S4)·미 육군 병기국 노획 보고서(P2-S7)·TM-E 30-480(P2-S1)·하라 토미오(P2-S5) 원문 직접 열람으로 수치 교차검증 및 열람 상태 갱신 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-576]
1. 대상 정본 문서: JP_01-tanks_part2 (japan/01-tanks.md)
2. 검증 주제: 방위연구소 전사총서·미 육군 아베딘 보고서(NARA RG 156)·TM-E 30-480·하라 토미오 원문 대조
3. 미해결/불일치 쟁점:
제식 중형전차 6·시제 중형전차 4·해군 수륙양용/육군 도하 4개 기종군의 제원·연도별 생산량·47mm/75mm 관통 수치를 2차 인용·메타데이터 확인 상태로 수록
4. 권장 검증 방법 및 1차 사료:
방위연구소 전사총서 『陸軍軍戦備』(P2-S4)·미 육군 병기국 노획 보고서(P2-S7)·TM-E 30-480(P2-S1)·하라 토미오(P2-S5) 원문 직접 열람으로 수치 교차검증 및 열람 상태 갱신 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-576_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-576"
  target_doc: "JP_01-tanks_part2"
  github_path: "japan/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
