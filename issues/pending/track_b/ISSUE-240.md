---
issue_id: "ISSUE-240"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "FR_12-population"
github_path: "france/12-population.md"
canonical_md_path: "content/track_b_countries/france/12-population.md"
supplement_target_path: "content/supplements/track_b/ISSUE-240_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-240] 독일 파견 프랑스 노동력(PG·전환포로·릴레브·STO·추방자) 중복 제거 순인원 및 본토 내 OT·S-Betriebe 통계 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-240`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/12-population.md`
- **관련 문서/파트:** `FR_12-population`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
STO 단독 약 60만~65만 명, 민간노동자 합산 약 100만~120만 명, PG 포함 누적 약 230만~250만 명(1944년 중반 동시 체류 약 160만~180만 명); 본토 내 OT·S-Betriebe 약 100만~150만 명 편차

## 3. 원인 분석 및 권장 검증 방법
1943년 이후 PG 약 22만~25만 명의 민간노동자(Transformés) 신분 전환에 따른 중복 집계 및 알자스-모젤 포함 여부 차이. BA-MA 독일 노동동원 통계 및 프랑스 국립문서보관소(AN) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-240]
1. 대상 정본 문서: FR_12-population (france/12-population.md)
2. 검증 주제: 독일 파견 프랑스 노동력(PG·전환포로·릴레브·STO·추방자) 중복 제거 순인원 및 본토 내 OT·S-Betriebe 통계 대조
3. 미해결/불일치 쟁점:
STO 단독 약 60만~65만 명, 민간노동자 합산 약 100만~120만 명, PG 포함 누적 약 230만~250만 명(1944년 중반 동시 체류 약 160만~180만 명); 본토 내 OT·S-Betriebe 약 100만~150만 명 편차
4. 권장 검증 방법 및 1차 사료:
1943년 이후 PG 약 22만~25만 명의 민간노동자(Transformés) 신분 전환에 따른 중복 집계 및 알자스-모젤 포함 여부 차이. BA-MA 독일 노동동원 통계 및 프랑스 국립문서보관소(AN) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-240_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-240"
  target_doc: "FR_12-population"
  github_path: "france/12-population.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
