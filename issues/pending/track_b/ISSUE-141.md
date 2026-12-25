---
issue_id: "ISSUE-141"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-17"
related_doc: "DE_20-army-doctrine"
github_path: "germany/20-army-doctrine.md"
canonical_md_path: "content/track_b_countries/germany/20-army-doctrine.md"
supplement_target_path: "content/supplements/track_b/ISSUE-141_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-141] 1939~1945 기갑사단·보병사단 전시편제표(KStN) 변동 및 바르바로사 투입 사단·마필 수, 바그라티온 손실 편차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-141`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-17
- **원본 문서 경로:** `content/track_b_countries/germany/20-army-doctrine.md`
- **관련 문서/파트:** `DE_20-army-doctrine`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
바르바로사 독일 사단 148~153개(기갑 17~19개)·마필 60~62.5만 필(추산 ~75만 필), 기갑사단 전차 정원 324대(1939)→100~160대(1943~44), 바그라티온 중부집단군 손실 30~35만(S3) vs 40~45만 명(S5) 편차 확인

## 3. 원인 분석 및 권장 검증 방법
BA-MA RH 2 공식 KStN 편제표 및 MGFA Bd. 4·8(S3) 원문 통계표 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-141]
1. 대상 정본 문서: DE_20-army-doctrine (germany/20-army-doctrine.md)
2. 검증 주제: 1939~1945 기갑사단·보병사단 전시편제표(KStN) 변동 및 바르바로사 투입 사단·마필 수, 바그라티온 손실 편차 대조
3. 미해결/불일치 쟁점:
바르바로사 독일 사단 148~153개(기갑 17~19개)·마필 60~62.5만 필(추산 ~75만 필), 기갑사단 전차 정원 324대(1939)→100~160대(1943~44), 바그라티온 중부집단군 손실 30~35만(S3) vs 40~45만 명(S5) 편차 확인
4. 권장 검증 방법 및 1차 사료:
BA-MA RH 2 공식 KStN 편제표 및 MGFA Bd. 4·8(S3) 원문 통계표 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-141_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-141"
  target_doc: "DE_20-army-doctrine"
  github_path: "germany/20-army-doctrine.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
