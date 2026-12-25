---
issue_id: "ISSUE-159"
track: "B"
status: "open"
raw_status: "미해결"
issue_type: "수치 불일치"
registered_date: "2026-12-17"
related_doc: "FR_01-tanks_part2"
github_path: "france/01-tanks.md"
canonical_md_path: "content/track_b_countries/france/01-tanks.md"
supplement_target_path: "content/supplements/track_b/ISSUE-159_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22"
---

# [ISSUE-159] 1940-05-16 스톤 전투('Eure' 호 13대) 및 1944-09 동페르 전투(제112기갑여단 손실) 양측 전투상보 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-159`
- **상태:** `open` (미해결)
- **유형:** 수치 불일치
- **등록일:** 2026-12-17
- **원본 문서 경로:** `content/track_b_countries/france/01-tanks.md`
- **관련 문서/파트:** `FR_01-tanks_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL_ARCHIVE_2026-12-22`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
스톤 전투 빌로트 대위 'Eure' 호 13대 격파(완파 대 수리 가능 손상 구분), 동페르 전투 프랑스·미군 주장 Panther·Pz.IV 59~69대 격파 vs 독일군 완파 약 30~40여 대 + 회수 손상 편차 확인

## 3. 원인 분석 및 권장 검증 방법
프랑스·독일 양측 1차 전투상보(SHD·BA-MA) 및 Frieser(P2-S4)·Zaloga(P2-S3) 원문 대조 필요

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-159]
1. 대상 정본 문서: FR_01-tanks_part2 (france/01-tanks.md)
2. 검증 주제: 1940-05-16 스톤 전투('Eure' 호 13대) 및 1944-09 동페르 전투(제112기갑여단 손실) 양측 전투상보 대조
3. 미해결/불일치 쟁점:
스톤 전투 빌로트 대위 'Eure' 호 13대 격파(완파 대 수리 가능 손상 구분), 동페르 전투 프랑스·미군 주장 Panther·Pz.IV 59~69대 격파 vs 독일군 완파 약 30~40여 대 + 회수 손상 편차 확인
4. 권장 검증 방법 및 1차 사료:
프랑스·독일 양측 1차 전투상보(SHD·BA-MA) 및 Frieser(P2-S4)·Zaloga(P2-S3) 원문 대조 필요

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-159_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-159"
  target_doc: "FR_01-tanks_part2"
  github_path: "france/01-tanks.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
