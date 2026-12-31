# WW2_Archive 4·5단계 보완조사(Google Deep Research) 및 패치 반영 운영 가이드

본 문서는 미해결 이슈(`issues/master_issues_all.json`)를 **원클릭 지령서(Brief)**로 실행하고, 검증 완료된 사료를 원본 훼손 없이 오버라이드 레이어(`content/supplements/`)에 안전하게 반영하는 표준 절차를 정의한다.

---

## 1. 전체 흐름 요약

```mermaid
flowchart LR
  A["issues/master_issues_all.json\n(미해결 open 이슈)"] --> B["generate_dr_briefs.py\n티어 분류 + 최적 묶음"]
  B --> C["tools/brief_launcher.html\n원클릭 로컬 런처"]
  C -->|"프롬프트 복사"| D["Google Deep Research\n1차 사료·아카이브 검증"]
  D -->|"결과 저장"| E["patches/incoming/DR-T1-A-0001.md"]
  E --> F["apply_dr_patch.py\n5단계 자동 패치 반영"]
  F --> G["content/supplements/{track_a,track_b}/\n{ISSUE-ID}_verified.md"]
  F --> H["patches/applied/DR-T1-A-0001.md\n+ 런처 자동 갱신"]
  G --> I["web/wiki/build_wiki.py\n위키·타임라인 자동 결합 배포"]
```

---

## 2. 이슈 3단계 티어(Tier) 및 묶음 규칙 (1/N 희석 방지)

| 티어 코드 | 분류 기준 | Brief당 최대 이슈 수 | Brief ID 규칙 | 권장 투입 순서 |
| :--- | :--- | :---: | :--- | :---: |
| **`T1_discrepancy_fact`** | 수치불일치(병력·사상자·생산량·표결 충돌) 및 구체적 사실·일시 검증 | **최대 4건** | `DR-T1-A-0001`, `DR-T1-B-0001` | **1순위 (최우선)** |
| **`T2_archive_media`** | 아카이브 문서번호(NARA/Bundesarchiv/IWM/Hansard 등), 사진·영상 카탈로그 대조 | **최대 6건** | `DR-T2-A-0001`, `DR-T2-B-0001` | **2순위** |
| **`T3_bulk_unverified`** | "외부 아카이브 원문 직접 열람 제한 세션..." 등 파트 단위 포괄 원문 대조 | **최대 5건** | `DR-T3-A-0001`, `DR-T3-B-0001` | **3순위** |

- 동일 문서(`doc_id`) 내에서만 묶이며, 각 Brief에는 문서 전체가 아니라 **이슈와 직접 연결된 사건 문단(또는 제원표 행) + 기존 `[출처 및 사료 검증]` 관련 행 + `[수치·사료 불일치 분석]` 관련 행**만 발췌된다.

---

## 3. 4단계: 원클릭 로컬 런처로 Google Deep Research 실행

1. **런처 열기 (서버 불필요):**
   - 탐색기에서 `tools/brief_launcher.html`을 더블클릭해 브라우저로 바로 연다(단일 파일 자체 포함형, CORS 오류 없음).
2. **필터 선택:**
   - 최우선 과제인 **`T1 수치·사실`** + **`미완료만 보기`**를 켜고 원하는 연도(조사 A) 또는 국가(조사 B)를 선택한다.
3. **원클릭 복사 & 실행:**
   - 카드에서 **`[Deep Research 프롬프트 복사]`**를 클릭해 완성형 프롬프트 전문을 클립보드에 복사한다.
   - Google Deep Research(Gemini) 새 세션에 그대로 붙여넣고 실행한다.
4. **결과 저장:**
   - 카드의 **`[파일명 복사]`** 버튼(예: `DR-T1-A-0001.md`)을 눌러 파일명을 복사한 뒤, Deep Research 최종 보고서(최하단 `### [이슈ID] 최종 검증 패치` 블록 포함)를 **`patches/incoming/{Brief_ID}.md`**로 저장한다.
   - 런처에서 해당 카드의 `완료` 체크박스를 표시하면 브라우저(`localStorage`)에 즉시 기록된다.

---

## 4. 5단계: 검증 완료 패치 반영 및 런처 자동 갱신

> [!IMPORTANT]
> **회귀 0% 원칙 (`AGENTS.md` 1·5조):** AI 또는 스크립트가 `content/track_a_timeline/` 또는 `content/track_b_countries/`의 원본 `.md`를 직접 덮어쓰지 않는다. 모든 검증 완료 사료는 `content/supplements/{track_a,track_b}/{ISSUE-ID}_verified.md` 오버라이드 레이어에 저장된다.

1. **사전 점검 (Dry-run):**
   ```powershell
   python pipelines/common/apply_dr_patch.py --dry-run
   ```
2. **패치 일괄 반영:**
   ```powershell
   python pipelines/common/apply_dr_patch.py
   ```
   - `판정: resolved` 이슈 → `content/supplements/{track_a,track_b}/{ISSUE-ID}_verified.md` 생성 + `issues/master_issues_all.json` 상태 `resolved(해결)` 갱신
   - `판정: deferred` 이슈 → `issues/master_issues_all.json` 상태 `hold(보류)` 갱신
   - 처리 완료된 보고서 → `patches/incoming/`에서 `patches/applied/`로 자동 이동
   - `generate_dr_briefs.py` 자동 재실행 → 이미 `해결`된 이슈 제외 및 `patches/applied/` 반영 Brief 자동 완료 표시
3. **수동 재생성만 필요할 때:**
   ```powershell
   python pipelines/common/generate_dr_briefs.py
   ```
4. **위키·타임라인 반영 및 PR 제출:**
   ```powershell
   python web/wiki/build_wiki.py
   python pipelines/validate_ci.py
   pytest
   ```
   기능 브랜치에서 커밋·푸시 후 PR을 머지하면 GitHub Pages에 보충 사료가 자동 결합되어 배포된다.
