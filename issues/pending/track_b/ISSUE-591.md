---
issue_id: "ISSUE-591"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-21"
related_doc: "JP_03-naval-vessels_part1"
github_path: "japan/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/japan/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-591_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-591] 야마토급 배수량·무사시/야마토 피격탄수·항모 탑재기 정원 vs 실탑재·해군 항모 총척수(25 vs 29척) 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-591`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-21
- **원본 문서 경로:** `content/track_b_countries/japan/03-naval-vessels.md`
- **관련 문서/파트:** `JP_03-naval-vessels_part1`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
야마토급 기준 64~65,000t vs 공시 69,100t vs 만재 71,659~72,809t, 무사시 어뢰 19·폭탄 17 vs 미군 과다보고, 야마토 어뢰 10~13발, 항모 정원 vs 실전 탑재기, 해군 항모 25척 vs 육군/특설항모 포함 27~29척 편차

## 3. 원인 분석 및 권장 검증 방법
일본 공시 배수량 vs 기준/최종 만재 기준 차이, 예비기(보용기) 산입 여부, 육군 양륙항모(아키쓰마루 등) 포함 기준 및 공습 중복 보고 편차 1차 사료 교차검증 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-591]
1. 대상 정본 문서: JP_03-naval-vessels_part1 (japan/03-naval-vessels.md)
2. 검증 주제: 야마토급 배수량·무사시/야마토 피격탄수·항모 탑재기 정원 vs 실탑재·해군 항모 총척수(25 vs 29척) 대조
3. 미해결/불일치 쟁점:
야마토급 기준 64~65,000t vs 공시 69,100t vs 만재 71,659~72,809t, 무사시 어뢰 19·폭탄 17 vs 미군 과다보고, 야마토 어뢰 10~13발, 항모 정원 vs 실전 탑재기, 해군 항모 25척 vs 육군/특설항모 포함 27~29척 편차
4. 권장 검증 방법 및 1차 사료:
일본 공시 배수량 vs 기준/최종 만재 기준 차이, 예비기(보용기) 산입 여부, 육군 양륙항모(아키쓰마루 등) 포함 기준 및 공습 중복 보고 편차 1차 사료 교차검증 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-591_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-591"
  target_doc: "JP_03-naval-vessels_part1"
  github_path: "japan/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
