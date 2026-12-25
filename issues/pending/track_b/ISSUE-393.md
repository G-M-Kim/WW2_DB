---
issue_id: "ISSUE-393"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-19"
related_doc: "GB_16-industrial-centers-start"
github_path: "united-kingdom/16-industrial-centers-start.md"
canonical_md_path: "content/track_b_countries/united-kingdom/16-industrial-centers-start.md"
supplement_target_path: "content/supplements/track_b/ISSUE-393_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-393] 남부 3대 왕립해군공창(17번) 및 민간 조선소 신조 vs 수리 인력 분리 통계 및 GB_19 경계 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-393`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-19
- **원본 문서 경로:** `content/track_b_countries/united-kingdom/16-industrial-centers-start.md`
- **관련 문서/파트:** `GB_16-industrial-centers-start`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
클라이드(30~35%+)·북동부(35~40%)·벨파스트(10~12%)는 신조 GRT/배수량 기준 vs 남부 3대 왕립해군공창(포츠머스·데번포트·채텀, 합산 약 3.5만~4만 명)은 함정 수리·개장 중심 인력 구조 차이

## 3. 원인 분석 및 권장 검증 방법
Postan(S2)·Scott & Hughes(S5)·TNA ADM 116 원문 대조로 신조·수리 인력 분리 및 GB_19-naval-bases-start 군항 인프라 경계 정합 확인

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-393]
1. 대상 정본 문서: GB_16-industrial-centers-start (united-kingdom/16-industrial-centers-start.md)
2. 검증 주제: 남부 3대 왕립해군공창(17번) 및 민간 조선소 신조 vs 수리 인력 분리 통계 및 GB_19 경계 대조
3. 미해결/불일치 쟁점:
클라이드(30~35%+)·북동부(35~40%)·벨파스트(10~12%)는 신조 GRT/배수량 기준 vs 남부 3대 왕립해군공창(포츠머스·데번포트·채텀, 합산 약 3.5만~4만 명)은 함정 수리·개장 중심 인력 구조 차이
4. 권장 검증 방법 및 1차 사료:
Postan(S2)·Scott & Hughes(S5)·TNA ADM 116 원문 대조로 신조·수리 인력 분리 및 GB_19-naval-bases-start 군항 인프라 경계 정합 확인

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-393_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-393"
  target_doc: "GB_16-industrial-centers-start"
  github_path: "united-kingdom/16-industrial-centers-start.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
