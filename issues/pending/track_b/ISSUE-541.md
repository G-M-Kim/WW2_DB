---
issue_id: "ISSUE-541"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-20"
related_doc: "US_15-resources"
github_path: "united-states/15-resources.md"
canonical_md_path: "content/track_b_countries/united-states/15-resources.md"
supplement_target_path: "content/supplements/track_b/ISSUE-541_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-541] PAW 공식사 및 바루크 고무위원회 보고서(빅 인치·100옥탄·천연고무 비축·DPC GR-S) 원문 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-541`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/15-resources.md`
- **관련 문서/파트:** `US_15-resources`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
빅 인치(2,018km)/리틀 빅 인치(2,374km), 100옥탄 항공유(4만→51~58만 bbl/일, 연합국 90%), 연합국 전시 석유 70억 bbl 중 미국 60억 bbl, 1942-01-01 천연고무 비축(53만 vs 63만 롱톤) 및 DPC 51개 GR-S 공장(7억 달러·82만 롱톤)을 메타데이터 확인 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
PAW 공식사(S3) 및 Baruch Report(1942-09, S4) 원문 표 직접 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-541]
1. 대상 정본 문서: US_15-resources (united-states/15-resources.md)
2. 검증 주제: PAW 공식사 및 바루크 고무위원회 보고서(빅 인치·100옥탄·천연고무 비축·DPC GR-S) 원문 대조
3. 미해결/불일치 쟁점:
빅 인치(2,018km)/리틀 빅 인치(2,374km), 100옥탄 항공유(4만→51~58만 bbl/일, 연합국 90%), 연합국 전시 석유 70억 bbl 중 미국 60억 bbl, 1942-01-01 천연고무 비축(53만 vs 63만 롱톤) 및 DPC 51개 GR-S 공장(7억 달러·82만 롱톤)을 메타데이터 확인 상태로 수록
4. 권장 검증 방법 및 1차 사료:
PAW 공식사(S3) 및 Baruch Report(1942-09, S4) 원문 표 직접 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-541_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-541"
  target_doc: "US_15-resources"
  github_path: "united-states/15-resources.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
