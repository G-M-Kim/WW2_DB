# AGENTS.md — WW2_Archive (G-M-Kim/WW2_DB) 에이전트 절대 운영 규약

본 문서는 `G-M-Kim/WW2_DB` 저장소에서 작업하는 모든 Antigravity 및 AI 에이전트 세션이 예외 없이 준수해야 하는 절대 규칙을 정의한다.

---

## 1. 회귀 0% 원칙 (AI 원문 직접 편집 절대 금지)
1. `content/`(조사 A 연표 정본, 조사 B 국가별 정본)와 `data/`(구조화 JSON, 엔티티 인덱스, 지명 동의어 사전)의 본문 병합·파싱·정규화·검증은 **100% 결정론적 Python 스크립트(`pipelines/`)**로만 수행한다.
2. AI 에이전트가 원본 역사 서술, 제원표 수치, 출처 표, 불일치 분석 내용을 임의로 요약·생략·수정·재작성하는 행위를 **절대 금지**한다.
3. 사료 보완이나 오기 정정은 반드시 아래 두 경로 중 하나만 허용한다:
   - Google Drive 원본 문서 수정 후 파이프라인 재실행
   - `issues/pending/` 티켓 기반 사후 딥리서치 완료본을 `content/supplements/{track_a,track_b}/{ID}_verified.md` 오버라이드 레이어에 추가(원본 `.md` 덮어쓰기 금지)

---

## 2. 조사 A(타임라인) AI 큐레이션 세션 격리 강제
- 향후 조사 A(`1936~1945` 월별 연표)의 `curated/track_a/timeline_v2/` AI 큐레이션을 수행할 때는 반드시 **1개월 = 1독립 세션 격리**를 강제한다.
- 여러 월(예: 1분기·1년치)을 단일 세션에서 일괄 큐레이션하여 컨텍스트·토큰이 $1/N$로 희석되거나 사건 요약 품질이 저하되는 행위를 **절대 금지**한다.
- 각 월별 세션은 해당 월의 `data/track_a/ai_digest/{YYYY}/{YYYY-MM}_digest.json`과 관련 규칙만 로드해 독립 처리한다.

---

## 3. 하드 게이트(Hard Gate) 및 PR 차단 기준
다음 조건 중 하나라도 실패하면 커밋·PR을 절대 생성하지 않는다:
1. **2중 무결성 감사 통과 필수:** 모든 처리 문서에서 `split_retention_pct == 100.0`, `body_retention_pct == 100.0`, `table_column_mismatches == 0`, `orphan_lines_count == 0`.
2. **시설 규모 점수(`scale_score`) 엄격 검증:** 카테고리 `16~19`의 모든 시설 `scale_score`는 반드시 `1~10` 정수 또는 `null`이어야 한다(`0`, 범위 초과, 임의 문자열 금지).
3. **`INDEX.md` 경로 정합성:** 루트 `INDEX.md`는 절대 삭제·훼손하지 않으며, `content/track_b_countries/{country}/{NN-slug}.md` 154개 정본 경로와 1:1 일치해야 한다.
4. **빈 파일·누락 파트 차단:** Pre-flight 단계에서 1KB 미만 빈 `.docx`, 누락 문서, 누락 파트 번호(`_part1, _part3`인데 `_part2` 없음) 검출 시 즉시 중단한다.

---

## 4. 자산 보호 및 `verified` 사진 잠금
1. `media/entity_photos.yaml` 및 `media/timeline_photos.yaml`에서 `status: verified`로 확정된 항목은 파이프라인 재실행이나 수동 편집 시 **절대 덮어쓰거나 삭제하지 않는다**.
2. `_inputs/`, `_legacy_ref/`, `.env`는 `.gitignore`로 영구 차단하며 원시 `.docx`/`.xlsx`/임시 참조 파일이 Git 이력에 절대 커밋되지 않도록 한다.

---

## 5. 사후 딥리서치 보완 워크플로우 (`issues/pending/` → `content/supplements/`)
1. 활성+아카이브 마스터 제어판에서 추출된 미해결·보류 이슈는 `issues/pending/{track_a,track_b}/{ISSUE-ID}.md` (+ `.json`) 티켓으로 관리한다.
2. 구글 딥리서치 등으로 1차 사료 검증이 완료되면:
   - 검증 완료 사료를 `content/supplements/{track_a,track_b}/{ID}_verified.md`에 저장한다(YAML Frontmatter에 `target_doc`, `issue_id`, `verified_at`, `sources` 명시).
   - 해당 이슈 티켓을 `issues/resolved/{track_a,track_b}/`로 이동한다.
   - `pipelines/run_pipeline.py`를 재실행하면 빌드 레이어가 원본 `.md`를 훼손하지 않고 `dist_data/wiki_search_index.json` 및 위키에 보완 사료를 자동 결합한다.

---

## 6. 2단계 전체 이관(조사 A 완료 후) 실행 규칙
- 1단계(조사 B)는 이미 완료되어 `content/track_b_countries/`와 `data/track_b/`에 정본이 구축되어 있다.
- 2단계에서 Google Drive 전체 ZIP(조사 A + 제어판)이 `_inputs/full_drive_raw/`에 투입되면, 이미 완료된 조사 B 본문 재병합을 건너뛰고 조사 A 처리 + 통합 이슈 동기화 + 조사 A↔B 양방향 역링크(`dist_data/backlinks.json`) + 위키·타임라인 통합 빌드를 수행하기 위해 반드시 `--skip-track-b` 옵션을 사용한다:
  ```bash
  python pipelines/run_pipeline.py --mode track-a --input _inputs/full_drive_raw --control _inputs/control --skip-track-b
  ```
- 조사 B 원본 `.docx` 자체가 수정되어 재병합이 필요한 경우에만 `--mode track-b` 또는 `--mode all`을 명시적으로 실행한다.

---

## 7. 브랜치 및 PR 규칙
- `main` 브랜치에 직접 커밋·푸시하지 않는다.
- 모든 작업은 기능 브랜치(예: `feat/...`, `fix/...`, `data/...`)에서 수행하고 `pytest` + 감사 리포트 PASS + CI 검증을 통과한 뒤 Pull Request를 생성한다.
