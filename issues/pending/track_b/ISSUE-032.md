---
issue_id: "ISSUE-032"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_03-naval-vessels"
github_path: "germany/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/germany/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-032_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-032] 잠수함군(Phase 2-3: U-Boot Type II~XXIII) 총 취역·출격·손실 척수 및 연합국 상선 격침 GRT 차이

## 1. 기본 정보
- **이슈 ID:** `ISSUE-032`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/03-naval-vessels.md`
- **관련 문서/파트:** `DE_03-naval-vessels`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
총 취역 약 1,150~1,162척(전전 포함 1,170척대 문헌 존재), 출격 약 863척, 손실 약 757~785척(레겐보겐 자침 약 215~220척 분류 차이); 연합국 상선 격침 약 2,600~2,882척(1,350만~1,470만 GRT); Type XXI 118~120척·Type XXIII 61척(격침 4~5척)

## 3. 원인 분석 및 권장 검증 방법
노획·외국 발주 징발함(UD/UF/UIT) 합산 여부, 종전 자침·공습 손실 분류 및 단독/합동 격침 배분 기준 차이. BA-MA BdU 작전일지, Gröner Vol. 3, Rössler, Niestlé 원문 표 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-032]
1. 대상 정본 문서: DE_03-naval-vessels (germany/03-naval-vessels.md)
2. 검증 주제: 잠수함군(Phase 2-3: U-Boot Type II~XXIII) 총 취역·출격·손실 척수 및 연합국 상선 격침 GRT 차이
3. 미해결/불일치 쟁점:
총 취역 약 1,150~1,162척(전전 포함 1,170척대 문헌 존재), 출격 약 863척, 손실 약 757~785척(레겐보겐 자침 약 215~220척 분류 차이); 연합국 상선 격침 약 2,600~2,882척(1,350만~1,470만 GRT); Type XXI 118~120척·Type XXIII 61척(격침 4~5척)
4. 권장 검증 방법 및 1차 사료:
노획·외국 발주 징발함(UD/UF/UIT) 합산 여부, 종전 자침·공습 손실 분류 및 단독/합동 격침 배분 기준 차이. BA-MA BdU 작전일지, Gröner Vol. 3, Rössler, Niestlé 원문 표 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-032_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-032"
  target_doc: "DE_03-naval-vessels"
  github_path: "germany/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
