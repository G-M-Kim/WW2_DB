---
issue_id: "ISSUE-460"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-20"
related_doc: "US_04-aircraft_part3"
github_path: "united-states/04-aircraft.md"
canonical_md_path: "content/track_b_countries/united-states/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-460_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-460] USAAF Statistical Digest(P3-S5)·Swanborough(P3-S1)·Francillon(P3-S2)·Legg(P3-S3) 해군 함상공격기·비행정·수송·훈련기 생산량 원문 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-460`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-20
- **원본 문서 경로:** `content/track_b_countries/united-states/04-aircraft.md`
- **관련 문서/파트:** `US_04-aircraft_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
SBD(5,936 vs 해군 단독 4,983)·SB2C(7,140 vs 6,240)·TBF/TBM(9,839)·PBY(북미 3,305 vs 소련 GST 포함 4,051)·C-47(10,174 vs 민간/면허 포함 16,000+)·C-54(전시 1,080~1,163 vs 1,170)·CG-4A(13,909)·PT-17(8,584 vs 예비부품 환산 10,626) 수치를 2차 인용·메타데이터 상태로 수록

## 3. 원인 분석 및 권장 검증 방법
USAAF Statistical Digest(1945-12) 및 Swanborough·Francillon·Legg 원문 생산표 직접 열람으로 공장별·군종별 인수 수치 교차검증 후 열람 상태 갱신

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-460]
1. 대상 정본 문서: US_04-aircraft_part3 (united-states/04-aircraft.md)
2. 검증 주제: USAAF Statistical Digest(P3-S5)·Swanborough(P3-S1)·Francillon(P3-S2)·Legg(P3-S3) 해군 함상공격기·비행정·수송·훈련기 생산량 원문 대조
3. 미해결/불일치 쟁점:
SBD(5,936 vs 해군 단독 4,983)·SB2C(7,140 vs 6,240)·TBF/TBM(9,839)·PBY(북미 3,305 vs 소련 GST 포함 4,051)·C-47(10,174 vs 민간/면허 포함 16,000+)·C-54(전시 1,080~1,163 vs 1,170)·CG-4A(13,909)·PT-17(8,584 vs 예비부품 환산 10,626) 수치를 2차 인용·메타데이터 상태로 수록
4. 권장 검증 방법 및 1차 사료:
USAAF Statistical Digest(1945-12) 및 Swanborough·Francillon·Legg 원문 생산표 직접 열람으로 공장별·군종별 인수 수치 교차검증 후 열람 상태 갱신

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-460_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-460"
  target_doc: "US_04-aircraft_part3"
  github_path: "united-states/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
