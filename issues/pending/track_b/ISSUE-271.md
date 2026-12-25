---
issue_id: "ISSUE-271"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-19"
related_doc: "FR_20-army-doctrine"
github_path: "france/20-army-doctrine.md"
canonical_md_path: "content/track_b_countries/france/20-army-doctrine.md"
supplement_target_path: "content/supplements/track_b/ISSUE-271_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-271] 1940-05-10 프랑스 육군 사단 등급별(현역·A급·B급) 편성 수 및 기갑부대 전차·무전기 장착률(%) 1차 통계 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-271`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/20-army-doctrine.md`
- **관련 문서/파트:** `FR_20-army-doctrine`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1940-05 본토 약 90~100여 개 사단, 3개 DLM·4개 DCR·약 40여 개 독립 BCC 대대, 총 전차 3,200~3,500대(북동부 일선 2,200~2,500대)를 2차 인용 기준으로 수록

## 3. 원인 분석 및 권장 검증 방법
SHAT/SHD 공식 사단 전사 총서(GUF, S7) 및 Doughty(S2·S4)·Frieser(S5) 원문 표 대조로 기종별 무전기 장착률·사단 편제 검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-271]
1. 대상 정본 문서: FR_20-army-doctrine (france/20-army-doctrine.md)
2. 검증 주제: 1940-05-10 프랑스 육군 사단 등급별(현역·A급·B급) 편성 수 및 기갑부대 전차·무전기 장착률(%) 1차 통계 대조
3. 미해결/불일치 쟁점:
1940-05 본토 약 90~100여 개 사단, 3개 DLM·4개 DCR·약 40여 개 독립 BCC 대대, 총 전차 3,200~3,500대(북동부 일선 2,200~2,500대)를 2차 인용 기준으로 수록
4. 권장 검증 방법 및 1차 사료:
SHAT/SHD 공식 사단 전사 총서(GUF, S7) 및 Doughty(S2·S4)·Frieser(S5) 원문 표 대조로 기종별 무전기 장착률·사단 편제 검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-271_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-271"
  target_doc: "FR_20-army-doctrine"
  github_path: "france/20-army-doctrine.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
