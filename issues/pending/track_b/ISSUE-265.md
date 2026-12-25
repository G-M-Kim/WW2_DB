---
issue_id: "ISSUE-265"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "검증 대기"
registered_date: "2026-12-19"
related_doc: "FR_18-air-bases-start"
github_path: "france/18-air-bases-start.md"
canonical_md_path: "content/track_b_countries/france/18-air-bases-start.md"
supplement_target_path: "content/supplements/track_b/ISSUE-265_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-265] 1939-09 null 처리된 북동부 전방 분산장군(Terrains de desserrement 100여 개소) 및 원격 식민지 비행장군 개별 제원 검증

## 1. 기본 정보
- **이슈 ID:** `ISSUE-265`
- **상태:** `open` (미해결)
- **유형:** 검증 대기
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/france/18-air-bases-start.md`
- **관련 문서/파트:** `FR_18-air-bases-start`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
북동부 분산 비행장 총수 문헌 편차(80~120개소 vs 예비 포함 200+) 및 인도차이나·서/적도아프리카·마다가스카르 원격 기지 개별 활주로·가용기 1차 통계 결여로 RUBRIC null 처리

## 3. 원인 분석 및 권장 검증 방법
SHD(S1)·Anciens Aérodromes(S3)·Ferry/Ehrengardt(S8) 1차 자료로 대표 분산장·원격 기지 정량 제원 확보 후 분리 승격 또는 null 유지 최종 판정 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-265]
1. 대상 정본 문서: FR_18-air-bases-start (france/18-air-bases-start.md)
2. 검증 주제: 1939-09 null 처리된 북동부 전방 분산장군(Terrains de desserrement 100여 개소) 및 원격 식민지 비행장군 개별 제원 검증
3. 미해결/불일치 쟁점:
북동부 분산 비행장 총수 문헌 편차(80~120개소 vs 예비 포함 200+) 및 인도차이나·서/적도아프리카·마다가스카르 원격 기지 개별 활주로·가용기 1차 통계 결여로 RUBRIC null 처리
4. 권장 검증 방법 및 1차 사료:
SHD(S1)·Anciens Aérodromes(S3)·Ferry/Ehrengardt(S8) 1차 자료로 대표 분산장·원격 기지 정량 제원 확보 후 분리 승격 또는 null 유지 최종 판정 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-265_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-265"
  target_doc: "FR_18-air-bases-start"
  github_path: "france/18-air-bases-start.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
