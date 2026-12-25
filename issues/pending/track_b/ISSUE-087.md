---
issue_id: "ISSUE-087"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-16"
related_doc: "DE_08-political-personnel_part2"
github_path: "germany/08-political-personnel.md"
canonical_md_path: "content/track_b_countries/germany/08-political-personnel.md"
supplement_target_path: "content/supplements/track_b/ISSUE-087_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-087] 헝가리·네덜란드 유대인 이송·사망 통계, 프라이슬러 사형 선고 및 7·20 후속 처형자 통계 검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-087`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/08-political-personnel.md`
- **관련 문서/파트:** `DE_08-political-personnel_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
1944년 헝가리 유대인 아우슈비츠 이송 약 43.7만 명, 네덜란드 유대인 사망 약 10.2만 명(약 75%), 프라이슬러 인민법원 사형 선고 약 2,600건, 7·20 사건 처형자 수(직접 연루 약 150~200명 vs 게비터 작전·종전 확장 합산 약 4,980명) 1차 원문 교차검증 미완료

## 3. 원인 분석 및 권장 검증 방법
집계 기간·사건 포괄 범위(직접 연루 vs 반체제 일제 검거) 차이. 야드 바셈·USHMM·독일 연방아카이브(BArch) 인민법원 및 게슈타포 원표 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-087]
1. 대상 정본 문서: DE_08-political-personnel_part2 (germany/08-political-personnel.md)
2. 검증 주제: 헝가리·네덜란드 유대인 이송·사망 통계, 프라이슬러 사형 선고 및 7·20 후속 처형자 통계 검증
3. 미해결/불일치 쟁점:
1944년 헝가리 유대인 아우슈비츠 이송 약 43.7만 명, 네덜란드 유대인 사망 약 10.2만 명(약 75%), 프라이슬러 인민법원 사형 선고 약 2,600건, 7·20 사건 처형자 수(직접 연루 약 150~200명 vs 게비터 작전·종전 확장 합산 약 4,980명) 1차 원문 교차검증 미완료
4. 권장 검증 방법 및 1차 사료:
집계 기간·사건 포괄 범위(직접 연루 vs 반체제 일제 검거) 차이. 야드 바셈·USHMM·독일 연방아카이브(BArch) 인민법원 및 게슈타포 원표 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-087_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-087"
  target_doc: "DE_08-political-personnel_part2"
  github_path: "germany/08-political-personnel.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
