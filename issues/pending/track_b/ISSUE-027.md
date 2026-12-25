---
issue_id: "ISSUE-027"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_03-naval-vessels"
github_path: "germany/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/germany/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-027_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-027] 대형 수상전투함군(Phase 2-1) 공칭 vs 기준·만재 배수량 및 항속거리 차이

## 1. 기본 정보
- **이슈 ID:** `ISSUE-027`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/03-naval-vessels.md`
- **관련 문서/파트:** `DE_03-naval-vessels`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Bismarck 공칭 35,000t vs 기준 41,700~42,900t(만재 50,300~52,600t), Scharnhorst 공칭 26,000t vs 기준 31,500~32,100t, Deutschland급 공칭 10,000t vs 기준 10,600~12,100t(항속 10,000~19,000해리), Hipper급 공칭 10,000t vs 기준 14,050~14,800t

## 3. 원인 분석 및 권장 검증 방법
베르사유·영독 해군협정 한도 은폐용 공칭 톤수 축소 공표, 전시 대공포 증설에 따른 시기별 배수량 증가 및 순항속도별 항속 기준 차이. BA-MA RM 20 제원 원장 및 Gröner Vol. 1·Koop & Schmolke 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-027]
1. 대상 정본 문서: DE_03-naval-vessels (germany/03-naval-vessels.md)
2. 검증 주제: 대형 수상전투함군(Phase 2-1) 공칭 vs 기준·만재 배수량 및 항속거리 차이
3. 미해결/불일치 쟁점:
Bismarck 공칭 35,000t vs 기준 41,700~42,900t(만재 50,300~52,600t), Scharnhorst 공칭 26,000t vs 기준 31,500~32,100t, Deutschland급 공칭 10,000t vs 기준 10,600~12,100t(항속 10,000~19,000해리), Hipper급 공칭 10,000t vs 기준 14,050~14,800t
4. 권장 검증 방법 및 1차 사료:
베르사유·영독 해군협정 한도 은폐용 공칭 톤수 축소 공표, 전시 대공포 증설에 따른 시기별 배수량 증가 및 순항속도별 항속 기준 차이. BA-MA RM 20 제원 원장 및 Gröner Vol. 1·Koop & Schmolke 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-027_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-027"
  target_doc: "DE_03-naval-vessels"
  github_path: "germany/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
