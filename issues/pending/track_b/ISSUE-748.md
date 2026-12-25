---
issue_id: "ISSUE-748"
track: "B"
status: "hold"
raw_status: "보류(사람/오프라인 검토 필요)"
issue_type: "원문검증필요"
registered_date: "2026-12-24"
related_doc: "IT_04-aircraft_part2"
github_path: "italy/04-aircraft.md"
canonical_md_path: "content/track_b_countries/italy/04-aircraft.md"
supplement_target_path: "content/supplements/track_b/ISSUE-748_verified.md"
source_sheet: "WW2_Archive_MASTER_CONTROL"
---

# [ISSUE-748] IT_04-aircraft_part2 핵심 1차·공식 전사(USAM) 및 폭격·뇌격·공격기 전문서 원문 세부 페이지·ISBN 대조

## 1. 기본 정보
- **이슈 ID:** `ISSUE-748`
- **상태:** `hold` (보류(사람/오프라인 검토 필요))
- **유형:** 원문검증필요
- **등록일:** 2026-12-24
- **원본 문서 경로:** `content/track_b_countries/italy/04-aircraft.md`
- **관련 문서/파트:** `IT_04-aircraft_part2`
- **동기화 출처 시트:** `WW2_Archive_MASTER_CONTROL`

## 2. 기존 서술 · 출처별 수치 및 불일치 사유
P2-S1(Thompson), P2-S3(Dimensione Cielo Vol. 4~6), P2-S4(Garello/Alegi Z.1007·Z.1018), P2-S6(Mattioli/Gori SM.79 뇌격대), P2-S7(BR.20), P2-S8(Garello Piaggio P.108), P2-S9(Ba.65·Ba.88·SM.85), P2-S10(Alegi Caproni Ca.310~314), P2-S12(USAM 공식 생산 대장) 등 2차 인용·메타데이터 확인 항목 원문 대조 대기 (2026-12-24 기존 결번 시트 복원) | [2026-12-24 1차 보완감사 반영] P2-S3(Vol.4 Bombardieri·Vol.5~6 Bombardieri Ricognitori·ISBN 이전 판본), P2-S4·S9(Z.1018·Ba.88·SM.85 Ali d'Italia 본편 단독권 부재 분리), P2-S6(Mattioli Osprey CA 106 2014년 확정·Gori 분리), P2-S7(1966 Profile ISBN 이전), P2-S10(Aero Fan 발행사 Giorgio Apostolo Editore 교정), P2-S11(Green Vol.7~10에 Wellington·Lancaster·B-17F·G4M1 미수록 범위 오류 포착), P2-S12(로마 USAM Registri MM·DGCA 오프라인 원장 특정).

## 3. 원인 분석 및 권장 검증 방법
비공개 오프라인 원사료(로마 USAM Registri MM·DGCA 인수대장) 및 인쇄 단행본/정기간행물(Dimensione Cielo·Ali d'Italia·Aero Fan·Thompson·Mattioli) 실물 직접 열람 없이는 세부 페이지·MM 시리얼·미확인 ISBN 확정 불가하므로 확인 범위만 정본 보강 후 보류 전환; P2-S11 연합·일본군 비교 제원은 별도 표준 문헌 보강 필요.

## 4. 사후 딥리서치 투입용 프롬프트 템플릿
```text
[WW2_Archive 사후 보완조사 요청 — ISSUE-748]
1. 대상 정본 문서: IT_04-aircraft_part2 (italy/04-aircraft.md)
2. 검증 주제: IT_04-aircraft_part2 핵심 1차·공식 전사(USAM) 및 폭격·뇌격·공격기 전문서 원문 세부 페이지·ISBN 대조
3. 미해결/불일치 쟁점:
P2-S1(Thompson), P2-S3(Dimensione Cielo Vol. 4~6), P2-S4(Garello/Alegi Z.1007·Z.1018), P2-S6(Mattioli/Gori SM.79 뇌격대), P2-S7(BR.20), P2-S8(Garello Piaggio P.108), P2-S9(Ba.65·Ba.88·SM.85), P2-S10(Alegi Caproni Ca.310~314), P2-S12(USAM 공식 생산 대장) 등 2차 인용·메타데이터 확인 항목 원문 대조 대기 (2026-12-24 기존 결번 시트 복원) | [2026-12-24 1차 보완감사 반영] P2-S3(Vol.4 Bombardieri·Vol.5~6 Bombardieri Ricognitori·ISBN 이전 판본), P2-S4·S9(Z.1018·Ba.88·SM.85 Ali d'Italia 본편 단독권 부재 분리), P2-S6(Mattioli Osprey CA 106 2014년 확정·Gori 분리), P2-S7(1966 Profile ISBN 이전), P2-S10(Aero Fan 발행사 Giorgio Apostolo Editore 교정), P2-S11(Green Vol.7~10에 Wellington·Lancaster·B-17F·G4M1 미수록 범위 오류 포착), P2-S12(로마 USAM Registri MM·DGCA 오프라인 원장 특정).
4. 권장 검증 방법 및 1차 사료:
비공개 오프라인 원사료(로마 USAM Registri MM·DGCA 인수대장) 및 인쇄 단행본/정기간행물(Dimensione Cielo·Ali d'Italia·Aero Fan·Thompson·Mattioli) 실물 직접 열람 없이는 세부 페이지·MM 시리얼·미확인 ISBN 확정 불가하므로 확인 범위만 정본 보강 후 보류 전환; P2-S11 연합·일본군 비교 제원은 별도 표준 문헌 보강 필요.

[출력 요구사항]
- 확인된 1차 사료(문서번호·권/호·페이지·URL·ISBN·열람상태)와 수치 교차검증 결과를 정리하라.
- 임의 추정·날조를 금지하며, 오프라인 비공개 사료 등으로 확인 불가한 항목은 명시적으로 보류 표기하라.
- 완료본은 원본을 덮어쓰지 말고 `content/supplements/track_b/ISSUE-748_verified.md`에 아래 Frontmatter와 함께 저장하고, 본 티켓을 `issues/resolved/track_b/`로 이동하라:
  ---
  issue_id: "ISSUE-748"
  target_doc: "IT_04-aircraft_part2"
  github_path: "italy/04-aircraft.md"
  verified_at: "YYYY-MM-DD"
  sources: []
  ---
```
