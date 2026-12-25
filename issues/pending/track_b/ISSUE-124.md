---
issue_id: "ISSUE-124"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "원문검증필요"
registered_date: "2026-12-16"
related_doc: "DE_16-industrial-centers-start"
github_path: "germany/16-industrial-centers-start.md"
canonical_md_path: "content/track_b_countries/germany/16-industrial-centers-start.md"
supplement_target_path: "content/supplements/track_b/ISSUE-124_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-124] 1939-05-17 독일 제국 사업체·직업 인구조사(S2) 공업단지별 직접 고용 인력 1차 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-124`
- **상태:** `open` (미해결)
- **유형:** 원문검증필요
- **등록일:** 2026-12-16
- **원본 문서 경로:** `content/track_b_countries/germany/16-industrial-centers-start.md`
- **관련 문서/파트:** `DE_16-industrial-centers-start`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
20개 공업단지의 고용 인력(루르 100만+, 베를린 50~60만, 중부독일 30만+ 등)을 2차 학술 문헌 및 메타데이터 기준으로 수록; 전체 공업·수공업(Industrie und Handwerk) 대비 군수·기초소재 직접 공장 노동자 간 20~35% 편차 확인

## 3. 원인 분석 및 권장 검증 방법
Statistisches Reichsamt Arbeitsstättenzählung 1939 원문 통계표 직접 열람으로 단지별·업종별 고용 인력 교차검증 후 열람 상태 갱신

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-124]
1. 대상 정본 문서: DE_16-industrial-centers-start (germany/16-industrial-centers-start.md)
2. 검증 주제: 1939-05-17 독일 제국 사업체·직업 인구조사(S2) 공업단지별 직접 고용 인력 1차 대조
3. 미해결/불일치 쟁점:
20개 공업단지의 고용 인력(루르 100만+, 베를린 50~60만, 중부독일 30만+ 등)을 2차 학술 문헌 및 메타데이터 기준으로 수록; 전체 공업·수공업(Industrie und Handwerk) 대비 군수·기초소재 직접 공장 노동자 간 20~35% 편차 확인
4. 권장 검증 방법 및 1차 사료:
Statistisches Reichsamt Arbeitsstättenzählung 1939 원문 통계표 직접 열람으로 단지별·업종별 고용 인력 교차검증 후 열람 상태 갱신

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-124_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-124"
  target_doc: "DE_16-industrial-centers-start"
  github_path: "germany/16-industrial-centers-start.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
