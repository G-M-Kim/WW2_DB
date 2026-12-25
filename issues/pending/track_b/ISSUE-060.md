---
issue_id: "ISSUE-060"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "검증 대기"
registered_date: "2026-12-16"
related_doc: "DE_05-infantry-equipment_part3"
github_path: "germany/05-infantry-equipment.md"
canonical_md_path: "content/track_b_countries/germany/05-infantry-equipment.md"
supplement_target_path: "content/supplements/track_b/ISSUE-060_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-060] 독일 보병 무기·장비(DE_05) 전체 생산 결산표 및 1941~1942년 동부전선 동상 손실 통계 교차검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-060`
- **상태:** `open` (미해결)
- **유형:** 검증 대기
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/05-infantry-equipment.md`
- **관련 문서/파트:** `DE_05-infantry-equipment_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
DE_05 Part 1~3 통합 생산 결산표(소총·기관단총 1,650만~1,750만+정, 기관총 97만~100만 정, Panzerfaust 670만~825만 발 등) 및 1941-12~1942-02 동부전선 동상 환자 약 11만~22만+명 집계 기준 대조 미완료

## 3. 원인 분석 및 권장 검증 방법
독일 육군병기국·군수부 월별 원장 및 독일 육군 위생국(Heeressanitätsinspektion) 동계 비전투 손실 보고서 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-060]
1. 대상 정본 문서: DE_05-infantry-equipment_part3 (germany/05-infantry-equipment.md)
2. 검증 주제: 독일 보병 무기·장비(DE_05) 전체 생산 결산표 및 1941~1942년 동부전선 동상 손실 통계 교차검증
3. 미해결/불일치 쟁점:
DE_05 Part 1~3 통합 생산 결산표(소총·기관단총 1,650만~1,750만+정, 기관총 97만~100만 정, Panzerfaust 670만~825만 발 등) 및 1941-12~1942-02 동부전선 동상 환자 약 11만~22만+명 집계 기준 대조 미완료
4. 권장 검증 방법 및 1차 사료:
독일 육군병기국·군수부 월별 원장 및 독일 육군 위생국(Heeressanitätsinspektion) 동계 비전투 손실 보고서 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-060_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-060"
  target_doc: "DE_05-infantry-equipment_part3"
  github_path: "germany/05-infantry-equipment.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
