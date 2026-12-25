# WW2_Archive Pipeline Specification (v2.0 / Colab v1.3 Compatible)

본 문서는 `G-M-Kim/WW2_DB`의 2단계 이관 아키텍처와 결정론적 Python 파이프라인 규격을 정의한다.

---

## 1. 전체 2단계 이관 아키텍처

| 단계 | 범위 | 입력 | 실행 명령어 |
| :--- | :--- | :--- | :--- |
| **1단계 (완료/현재)** | 조사 B (7개국 × 22카테고리 = 154개 문서) 선행 이관 + 위키 1차 기반 + CI | `_inputs/track_b_raw/`, `_inputs/control/` | `python pipelines/run_pipeline.py --mode track-b --input _inputs/track_b_raw --control _inputs/control` |
| **2단계 (추후 확장)** | 조사 A 완료 후 전체 Drive ZIP 투입 + A↔B 양방향 역링크 + 통합 타임라인/위키 빌드 | `_inputs/full_drive_raw/`, `_inputs/control/` | `python pipelines/run_pipeline.py --mode track-a --input _inputs/full_drive_raw --control _inputs/control --skip-track-b` |

- `--skip-track-b` 옵션 지정 시 이미 구축된 `content/track_b_countries/`와 `data/track_b/`의 본문 병합은 건너뛰고, 조사 A 파이프라인 실행 + 활성/아카이브 엑셀 전체 이슈 통합 + 조사 A↔B 양방향 역링크(`dist_data/backlinks.json`) + 타임라인·위키 통합 빌드만 수행한다.

---

## 2. Colab Pipeline A v1.3에서 `pipelines/common/`으로 계승한 공통 규격

1. **XML 레벨 무손실 `.docx → Markdown` 변환 (`common/docx_converter.py`):**
   - Google Docs 스마트 칩·드롭다운(`<w:sdt>/<w:sdtContent>`)과 하이퍼링크(`<w:hyperlink>`)를 누락 없이 추출한다(`<w:sdtPr>` 옵션 목록 및 `<w:del>` 삭제 이력은 제외).
   - 표 셀 줄바꿈·병합(`gridSpan`, `vMerge`)·미이스케이프 파이프(`|`)를 방어하여 열 수 불일치 0건을 보장한다.
2. **2중 무결성 감사 (`common/markdown_utils.py`, `common/audit.py`):**
   - `split_retention_pct == 100.0` (구역 분리 전후 순수 콘텐츠 글자 보존율)
   - `body_retention_pct == 100.0` (병합 전후 본문 순수 콘텐츠 글자 보존율)
   - `table_column_mismatches == 0` (전 표 열 수 정합)
   - `orphan_lines_count == 0` (구조화 파싱 누락 줄 0건)
3. **하단 3대 검증 블록 통합 (`출처 및 사료 검증`, `수치·사료 불일치 분석`, `미해결 과제 및 검증 필요 항목`):**
   - 다중 파트 문서 병합 시 파트 접두사(`P1-S1`, `P2-S1` 등)를 보존·자동 부여하고 문서 최하단으로 통합한다.
   - 범위 ID 전개(`P1-S1~S3`, `ISS-079~081`, `ISSUE-001~003`) 및 본문 인라인 검토 플래그(`INLINE_REVIEW_PATTERNS`)를 자동 포착한다.
4. **활성 + 아카이브 제어판 다중 시트 통합 (`common/control_loader.py`):**
   - `WW2_Archive_MASTER_CONTROL_ARCHIVE*.xlsx` 전체를 시간순으로 먼저 로드한 뒤 활성 `WW2_Archive_MASTER_CONTROL.xlsx`를 마지막에 덮어써 최신 상태를 우선 적용한다(`[ARCHIVE-POINTER]` 안내 행 자동 제외).
5. **통일된 SHA-256 해시 (`SHA256_BASIS = "cleaned_markdown"`):**
   - `state/sync_manifest.json`과 각 `.md` YAML Frontmatter의 `sha256`을 모두 정제 Markdown(`cleaned_markdown`) 기준 앞 16자리로 통일한다.
6. **전역 역참조·백로그 인덱스 (`common/audit.py`):**
   - `issues/unverified_backlog.{json,md}`, `reports/edit_lookup_index.json`, `issues/ai_supplement_packs/{doc_id}_todo.json`을 동일 스키마로 생성한다.
7. **`status: verified` 사진 영구 잠금 (`common/wikimedia.py`):**
   - `media/entity_photos.yaml`과 `media/timeline_photos.yaml`에서 `status: verified` 항목은 재실행 시 절대 덮어쓰거나 삭제하지 않는다.

---

## 3. 조사 B 5단계 파이프라인 (`pipelines/track_b/`)

| Stage | 스크립트 | 핵심 기능 및 하드 게이트 |
| :--- | :--- | :--- |
| **B1** | `stage1_preflight_zip.py` | 활성+아카이브 `.xlsx`의 `Track_B_Index`(154건)와 `_inputs/track_b_raw/` `.docx` 매칭. 누락 문서, 누락 파트 번호, **1KB 미만 빈 `.docx`**, 중복 파일명 검출 시 즉시 중단(`--allow-partial` 지정 시 리포트 기록 후 스킵). |
| **B2** | `stage2_merge_track_b.py` | `.docx → Markdown` 무손실 변환, 분할 파트 병합(`content/track_b_countries/{country}/{NN-slug}.md`), YAML Frontmatter 생성, 3대 검증 블록 통합, 결정론적 앵커(`<a id="tb-{cc}-{nn}-{slug}"></a>`) 삽입. **하드 게이트 미달 시 non-zero 종료.** |
| **B3** | `stage3_extract_entities.py` | 6개 카테고리군(`01~06` 장비, `07~09` 인물, `10` 영상자료, `11~15` 기업·인구·지명·영토·자원, `16~19` 공업단지·군사기지, `20~22` 군사교리) 전용 파서로 `data/track_b/full_json/{country}/{NN-slug}.json`, `data/track_b/entities_index.json`, `data/track_b/place_aliases.json` 생성. `16~19`의 `scale_score`는 `1~10` 정수 또는 `null` 엄격 검증 + `16` vs `17` 비교 메타데이터 생성. |
| **B4** | `stage4_media_and_issues.py` | `01~09`, `16~19` 엔티티의 `media/entity_photos.yaml` 매니페스트 생성(`--fetch-photos` 시 Wikimedia API 조회, `verified` 절대 잠금) + 활성/아카이브 엑셀의 조사 B 미해결/보류 이슈를 `issues/pending/track_b/{ISSUE-ID}.{md,json}` 티켓(딥리서치 투입용 프롬프트 포함)으로 분리 + `issues/unverified_backlog.{md,json}`, `issues/discrepancies.md` 생성. |
| **B5** | `stage5_build_and_audit.py` | `content/track_b_countries/` + `content/supplements/track_b/`(오버라이드 레이어) + `place_aliases.json` + `entity_photos.yaml`을 결합해 `dist_data/wiki_search_index.json`, `dist_data/backlinks.json`, `reports/audit_report_track_b.{md,json}`, `reports/edit_lookup_index.json`, `state/` 스냅샷 생성 및 `web/wiki/` 정적 위키 데이터 연동. |

---

## 4. 사후 딥리서치 보완 오버라이드 레이어 (`common/supplements.py`)

```text
issues/pending/track_b/ISSUE-001.md   (딥리서치 프롬프트 포함)
        │
        ▼ (구글 딥리서치 검증 완료)
content/supplements/track_b/ISSUE-001_verified.md
        │  YAML Frontmatter: issue_id, target_doc, github_path, verified_at, sources
        ▼
issues/resolved/track_b/ISSUE-001.md  (티켓 이동)
        │
        ▼ (Stage B5 재실행 — 원본 content/track_b_countries/*.md는 0바이트 변경)
dist_data/wiki_search_index.json      (supplements[] 배열로 자동 결합)
```
