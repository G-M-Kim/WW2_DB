---
issue_id: "ISSUE-962"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치불일치"
registered_date: "2026-12-25"
related_doc: "SU_16-industrial-centers-start"
github_path: "soviet-union/16-industrial-centers-start.md"
canonical_md_path: "content/track_b_countries/soviet-union/16-industrial-centers-start.md"
supplement_target_path: "content/supplements/track_b/ISSUE-962_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-962] SU-IND-15(백해/북극해)·SU-IND-16(서부 병합지) null 항목 정량 보강 및 SU-IND-01~14 1941-06 고용/생산 비중 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-962`
- **상태:** `open` (미해결)
- **유형:** 수치불일치
- **등록일:** 2026-12-25
- **원본 문서 경로:** `content/track_b_countries/soviet-union/16-industrial-centers-start.md`
- **관련 문서/파트:** `SU_16-industrial-centers-start`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
SU-IND-15(몰로톱스크·노릴스크·보르쿠타 1941-06 순수 조업 인원 vs NKVD 굴라그 건설 인력 20%+ 괴리 → null); SU-IND-16(리가·탈린·리보프·비아위스토크 1940~41 루블 환산 과도기 단절 → null); SU-IND-01(모스크바 시 14~15% vs 광역 20~23%); SU-IND-02(키로프 단독 7~8 vs 레닌그라드 광역 9); SU-IND-10(우랄 1940 총공업 10~12% vs 철강/군수 20%+) 정밀 대조

## 3. 원인 분석 및 권장 검증 방법
RGAE Fond 4372·1562 1940~41 지역별 공업 센서스 및 NKVD 굴라그 건설 원장 교차검증으로 null 해소 가능 여부 확인 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-962]
1. 대상 정본 문서: SU_16-industrial-centers-start (soviet-union/16-industrial-centers-start.md)
2. 검증 주제: SU-IND-15(백해/북극해)·SU-IND-16(서부 병합지) null 항목 정량 보강 및 SU-IND-01~14 1941-06 고용/생산 비중 대조
3. 미해결/불일치 쟁점:
SU-IND-15(몰로톱스크·노릴스크·보르쿠타 1941-06 순수 조업 인원 vs NKVD 굴라그 건설 인력 20%+ 괴리 → null); SU-IND-16(리가·탈린·리보프·비아위스토크 1940~41 루블 환산 과도기 단절 → null); SU-IND-01(모스크바 시 14~15% vs 광역 20~23%); SU-IND-02(키로프 단독 7~8 vs 레닌그라드 광역 9); SU-IND-10(우랄 1940 총공업 10~12% vs 철강/군수 20%+) 정밀 대조
4. 권장 검증 방법 및 1차 사료:
RGAE Fond 4372·1562 1940~41 지역별 공업 센서스 및 NKVD 굴라그 건설 원장 교차검증으로 null 해소 가능 여부 확인 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-962_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-962"
  target_doc: "SU_16-industrial-centers-start"
  github_path: "soviet-union/16-industrial-centers-start.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
