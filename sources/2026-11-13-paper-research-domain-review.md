# Paper Research 나머지 기능 레퍼런스 검토 — 2026-11-13

## 범위·판단 원칙

대상은 paper-research의 탐색·인용·비판적 평가·설계/재현·자료정제·통계·간호 보고기준·집필이다. 최근 한 달(2026-10-13~11-13) 연구를 우선 찾되, 연구방법 기준은 현행 공식 원전을 적용한다. 오래된 유효 기준을 최근 논문으로 대체하지 않는다. 본문에 이미 있는 규칙을 다시 추가하지 않는다. 서지/초록만 확인한 후보와 방법·결과/한계까지 확인한 근거를 구분한다.

## 최근 관련 연구

### Eran Hirsch 외 — Who is the Agent to Blame?

- [EMNLP 2026 원문](https://aclanthology.org/2026.emnlp-main.1681.pdf), 논문 표제의 행사일은2026-10-24~29. 최초 온라인 게시일은 별도 확인하지 않았다.
- Mohit Bansal·Ido Dagan 등이 공저. §4–6 및 부록의 실험 모델 확인.3개 deep research 시스템과20개 과제를 대상으로 인용 오류가 생기는 단계를 추적한다. 서지 존재 여부만이 아니라 입력의 근거·출력의 인용·지원 범위를 나눠 평가한다.
- 판단: 현재 Evidence contract와 writing.md가 실제 출처·주장 대응 및 중간 요약을 원문 근거로 간주하지 않는 범위를 이미 다룬다. **유지**, 상시 다중 에이전트 심사 추가 없음. 특정 시스템의 오류 비율을 전체 연구 에이전트의 오류율로 일반화하지 않는다.

### Christophe Cruz 외 — PARIS

- [arXiv 2611.12222](https://arxiv.org/abs/2611.12222), 제출2026-11-09. [PDF](https://arxiv.org/pdf/2611.12222) §3, §7.2–7.5를 확인했다. 프리프린트다.
- 15개 에이전트의 체계적 고찰 지원에서 검색 누락, 선별 수의 불일치, 사람 확인을 다른 LLM에 위임한 문제를 자체 사례감사로 보고한다. 두 사례·내부 모델 평가이며 독립적인 사람 검토와의 품질 검증은 아직 없다. 자체 QualityScore는 검색 재현율이나 원고 품질의 보증이 아니다.
- 판단: PRISMA 준수라는 이름이나 검토 에이전트 수보다 실제 검색/선정 기록을 확인하는 기존 방향을 유지. **record/report/study와 실제 검토자·자동화 역할 구분을 명시**한다.15에이전트 구조나 점수 임계값,3개 강제승인단계를 복제하지 않는다.

### 본문 접근이 부족해 변경 근거에서 제외

- Coakley 외, [The shift toward open and reproducible AI research](https://www.nature.com/articles/s44488-026-00015-x),2026-10-22: 검색에 노출된 초록·서지 확인만 가능했고 원문/공식PDF 직접조회는 인증 리디렉션으로 실패했다. 수집 성공이나 독립 재현 검증으로 표시하지 않는다.
- [StatLLM](https://www.nature.com/articles/s41597-026-06731-4)은2026-02-06 발표로 최근 한 달 범위 밖이다. 최신 Astra의 통계 수행 품질 근거로 사용하지 않았다.

## 기능별 공식 근거와 최소 결정

### 1. 문헌 탐색·선정 — 일부 구체화

- [Cochrane Handbook chapter4](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04), §4.6.2/4.6.3: 하나의 연구에 속한 여러 보고물을 연결하고 연구 단위로 다룬다. 부차 보고물은 추가 정보를 가질 수 있으므로 무조건 버리지 않는다.
- [PRISMA2020 checklist](https://www.prisma-statement.org/s/PRISMA_2020_checklist-ab3g.pdf),7–9/16a: 검색식·선별/추출 수행자·독립성·자동화·검색부터 포함까지의 실제 흐름을 보고한다.
- 적용: discovery.md의 systematic review 조건부 항목만 구체화. 짧은 탐색에 완전한 고찰·별도ledger·독립 검토자 의무를 추가하지 않는다.

### 2. 인용·주장 검증 — 유지

- [ICMJE manuscript preparation](https://www.icmje.org/recommendations/browse/manuscript-preparation/preparing-for-submission.html),References: 인용은 실제 주장과 맞아야 하며 서지는 원출처 또는 검증된 서지원을 확인한다. 철회 상태도 확인하며 철회를 논하는 인용과 근거로 쓰는 인용은 구분한다.
- 현재 SKILL.md의 접근 깊이/버전·철회·원문위치·허위DOI금지, writing.md의 주장-출처 대응으로 이미 다룬다. 추가문구 없음.

### 3. 비판적 평가·연구 설계·재현 — 유지 + 승인된 공통 범위 보존

- 현재 appraisal.md는 오류/보강필요/추론을 나누고 보고되지 않은 것을 수행하지 않은 것으로 단정하지 않는다. reproduction.md는 코드 실행·부분 재현·독립 구현을 구별한다. 이를 유지한다.
- 공통 질문 보존 보완은 [LiveAsset](https://arxiv.org/abs/2611.11560),[Learning to Steer](https://arxiv.org/abs/2610.22316),[Correction or Manipulation](https://arxiv.org/abs/2610.36453)의 관련 절을 앞선 검토에서 확인한 근거를 재사용했다. 적용된 문구의 모델 행동 효과는 아직 검증하지 않았다.

### 4. 자료 수집·정제·개인정보 — 유지

- [ASA Ethical Guidelines](https://www.amstat.org/your-career/ethical-guidelines-for-statistical-practice),2022,Principles B/D: 자료 출처·사용 적합성, 기밀성, 승인 범위, 최소수집, 재식별 위험을 확인한다.
- nursing-data.md의 원본보존·재실행script·결측코드/제외근거·합성자료표시·기관권한 경계가 이미 해당 내용을 다룬다. 임상/IRB 판단이나 실제 참여자 작업 자동화는 추가하지 않는다.

### 5. 통계·SPSS/AMOS/R·결과서술 — 유지

- ICMJE Statistics/Results는 방법을 검증 가능하게 보고하고 효과크기·불확실성을 함께 제시하며 p값에만 의존하지 않도록 한다.
- nursing-analysis.md에는 설계·척도·독립/군집 구조·결측/다중비교·비유의결과 해석 및 실제 출력/표/문장 대조가 이미 있다. 추가 모델특정 제한이나 분석법 고정 규칙은 넣지 않는다.
- 이번 검토는 특정자료의 통계적 정답이나 실행 엔진 호환성 검증이 아니다. 통계 영역마다 최근한달 신규 근거가 발견됐다고 주장하지 않는다.

### 6. 연구 유형별 보고 지침 — 선택표1곳 보완

- [SPIRIT–CONSORT 공식 사이트](https://www.consort-spirit.org/): 현행2025지침에서 SPIRIT은 시험 프로토콜, CONSORT는 결과보고에 해당한다.
- nursing.md의 무작위중재 선택표에 두 역할을 구별했다. 기존 현행판/적합성 확인을 유지하며 판번호나 모든확장판을 공통스킬에 고정하지 않는다.

### 7. 집필·투고 — 조건부 확인 보완

- [ICMJE AI use by authors](https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html): 적용 학술지는 실제 AI사용을 공개하며 인간 저자가 정확성·무결성에 책임진다.
- writing.md에 투고/제출 점검 요청일 때 대상 학술지·기관의 정책과 실제 사용을 확인하도록 구체화. 단순 교정에 제출 절차를 강제하지 않고, 미확인 정책·미수행 인간검토를 완료로 만들지 않는다.

### 8. 플러그인 검사 — 재현된 누락 수정

참고 링크가0개면 기존 존재검사가0회가 되어 빈 스킬도 통과했다. 필수8참고 경로와 파일을 확인하도록 수정했다. 실제 적용본은 정상플러그인 통과·빈fixture실패를 확인했다. 이는 구조 무결성 보완이지 연구 내용과 모델 판단의 정확성 검사라 주장하지 않는다.

## 제외한 확장

새 논문을 이유로 자동 문헌고찰 엔진·통계 프로그램·검토자팀·강제 승인단계·개인 연구 데이터나 대화내용을 공유플러그인에 추가하지 않았다. 공개자료 원문과 현재 실제지침의 연결만 변경 근거로 삼았다.
