---
issue_id: "ISSUE-306"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_03-naval-vessels_part3"
github_path: "united-kingdom/03-naval-vessels.md"
canonical_md_path: "content/track_b_countries/united-kingdom/03-naval-vessels.md"
supplement_target_path: "content/supplements/track_b/ISSUE-306_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-306] Flower급 코르벳 총량·Captain급 DE 전손 기준·잠수함 총 손실 및 왕립해군 인명 손실 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-306`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/03-naval-vessels.md`
- **관련 문서/파트:** `GB_03-naval-vessels_part3`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
Flower급 총 건조(267 vs 미 해군 역랜드리스·프랑스 징발 포함 294척), Captain급 DE 손실(직접 침몰 7 vs 전손 폐기 CTL 포함 15척), 잠수함 손실(74~76 vs 대여함 포함 77척+), 왕립해군·해병대 전사·실종(50,758명 vs 상선대 30,248명·영연방 합산 8.5만 명+) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
역랜드리스·타국 대여함 귀속, 완전 침몰 대 CTL 전손 기준 및 상선대·자치령 해군 포함 범위 차이. TNA Kew ADM 186/234·Roskill(P3-S3)·Hague/Lenton(P3-S4) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-306]
1. 대상 정본 문서: GB_03-naval-vessels_part3 (united-kingdom/03-naval-vessels.md)
2. 검증 주제: Flower급 코르벳 총량·Captain급 DE 전손 기준·잠수함 총 손실 및 왕립해군 인명 손실 1차 대조
3. 미해결/불일치 쟁점:
Flower급 총 건조(267 vs 미 해군 역랜드리스·프랑스 징발 포함 294척), Captain급 DE 손실(직접 침몰 7 vs 전손 폐기 CTL 포함 15척), 잠수함 손실(74~76 vs 대여함 포함 77척+), 왕립해군·해병대 전사·실종(50,758명 vs 상선대 30,248명·영연방 합산 8.5만 명+) 편차 확인
4. 권장 검증 방법 및 1차 사료:
역랜드리스·타국 대여함 귀속, 완전 침몰 대 CTL 전손 기준 및 상선대·자치령 해군 포함 범위 차이. TNA Kew ADM 186/234·Roskill(P3-S3)·Hague/Lenton(P3-S4) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-306_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-306"
  target_doc: "GB_03-naval-vessels_part3"
  github_path: "united-kingdom/03-naval-vessels.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
