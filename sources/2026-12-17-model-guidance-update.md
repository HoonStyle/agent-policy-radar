# 공식 모델·하네스 지침 변경 요약 — 2026-12-17

2026-12-17 19:42 KST에 `python3 scripts/policy_radar.py all`로 공식 인덱스 5개(후보 153건, 실패 0건)와 등록 출처 49개(오류 0건)를 수집하고, 2026-11-26 로컬 스냅샷과 본문 diff를 대조했다. 이어 2026-12-17 19:50 KST에 Google Antigravity(`agy`) 공식 라이브 문서(`antigravity.google`)를 직접 조회해 반영했다. 같은 날 `gpt-6.3-astra`와 `antigravity.google` 출처를 레지스트리·탐색기에 등록한 뒤 재실행해 공식 인덱스 6개(후보 180건, 실패 0건)와 등록 출처 56개(오류 0건)를 확인했다. 이 문서는 공식 문서에서 확인한 사실만 정리하며, 로컬 모델 성능 검증이나 하류 프로젝트 이행 완료를 뜻하지 않는다.

## 1. OpenAI: GPT-6.3 Astra 출시 및 API·Codex 종료 일정

- **GPT-6.3 Astra 출시 (2026-12-11):** `gpt-6.3-astra`가 Responses API, Chat Completions, Batch 및 Codex App/CLI에 공개되었다. 1,050,000 컨텍스트(최대 입력 922,000, 최대 출력 128,000, Codex 기본 컨텍스트 272,000), 지식 기준일 2026-05-18, 텍스트·이미지·오디오 입력을 지원한다. 표준 단가는 1M 토큰당 입력 $8 / 캐시 읽기 $0.40 / 출력 $40이며, 272,000 입력 토큰 초과 시 장문 단가(입력 $16 / 출력 $60)가 적용된다.
- **신규 API 기능 (Responses API):**
  - Persistent reasoning(베타, 턴당 최대 24시간, `reasoning.effort` 생략)
  - 네이티브 오디오 이해(`audio-understanding`)
  - 비디오 이해 도구(`video_read`)
- **호환성·이행 주의점 (GPT-6.2 Astra → GPT-6.3 Astra):**
  - `reasoning.mode: "pro"`(Pro mode)와 `service_tier: "ultrafast"`(Ultrafast mode)를 지원하지 않는다. Fast mode(`service_tier: "fast"`)는 지원한다.
  - Agents API의 기존 저장 에이전트·세션에서 `service_tier: "ultrafast"`를 사용 중이면 모델 변경과 같은 요청에서 `service_tier`를 지원되는 값으로 함께 변경해야 한다. `service_tier`를 생략하면 기존 `"ultrafast"`가 유지되어 업데이트가 실패한다.
  - 고정 reasoning effort는 `low`, `medium`, `high`, `xhigh`, `max`를 지원한다.
- **rolling guide 변경:** `developers.openai.com/api/docs/guides/latest-model.md`가 GPT-6.2 Astra/Sol 안내에서 **GPT-6.3 Astra**(`# Using GPT-6.3`) 안내로 교체되었다. 프롬프팅 모범 사례는 기존 프롬프트에서 시작해 포맷·스타일·프런트엔드 일반 지침을 하나씩 줄이며 동일 태스크로 비교할 것을 권고한다.
- **Codex 모델 구성 및 종료 일정:**
  - Codex 권장 모델: 고난도 작업은 `GPT-6.3 Astra`(기본 컨텍스트 272k), 일상 작업은 `GPT-6.2 Sol`(기본 컨텍스트 500k), 빠른 작업은 `GPT-6.1 Terra`.
  - **2026-12-02:** Codex 모델 선택기에서 `GPT-5.6 Sol`과 `GPT-5.6 Terra`가 제거되었다. **2026-12-23**부터 기존 스레드에서 다음 메시지 전송 시 각각 `GPT-6.2 Sol`, `GPT-6.1 Terra`로 자동 전환된다.
- **API 종료(Shutdown) 및 예고:**
  - **2026-12-01 종료 완료:** `gpt-image-1-mini`, `gpt-image-1.5`(`gpt-image-1.5-2025-12-16`), `chatgpt-image-latest`.
  - **2026-12-11 종료 완료:** `gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `gpt-5-pro`, `o3`, `o3-pro`.
  - **2026-12-15 종료 완료:** 셀프서비스 Fine-tuning API(`/v1/fine_tuning`) 및 대시보드 탭.
  - **2027-01-14 종료 예정:** `gpt-4o`, `gpt-4o-mini`, `gpt-4.1`, `gpt-4.1-mini` (권장 대체: `gpt-6-luna`).
  - **2027-06-01 종료 예정(12-01 신규 공지):** `gpt-realtime-2`, `gpt-live-1`.

출처:
- https://developers.openai.com/api/docs/changelog.md
- https://developers.openai.com/api/docs/models/gpt-6.3-astra.md
- https://developers.openai.com/api/docs/guides/latest-model.md
- https://developers.openai.com/api/docs/deprecations.md
- https://learn.chatgpt.com/docs/models.md

## 2. Anthropic / Claude Code: 하네스 지침 로딩 호환성 변경 및 API 업데이트

- **신규 프런티어 모델:** 2026-11-09 `Claude Fable 5.2` / `Mythos 5.2` 이후 2026-12-17 기준 Claude Platform 릴리스 노트에는 신규 프런티어 모델 출시 기재가 없다.
- **Claude Code 호환성 변경 (최신 2.1.351, 2026-12-16):**
  - **v2.1.347 (Breaking):** `CLAUDE_CONFIG_DIR` 환경변수가 설정되면 `~/.claude`의 지침(`CLAUDE.md`, `rules/`)이 더 이상 자동 로딩되지 않는다. 기존 지침을 유지하려면 `$CLAUDE_CONFIG_DIR/CLAUDE.md`에 `@~/.claude/CLAUDE.md`를 추가하고 `$CLAUDE_CONFIG_DIR/rules`를 `~/.claude/rules`에 심볼릭 링크해야 한다.
  - **v2.1.348:** 자동 메모리(`MEMORY.md`)는 더 이상 Claude가 반드시 엄격히 따라야 하는 지침(instructions)으로 제시되지 않는다. 엄격한 규칙은 `CLAUDE.md`에 두도록 변경되었다.
  - **v2.1.335:** `/claude-api prompt-audit`가 포괄적 ask-first 규칙, 무조건 위임 지침 등을 점검하도록 개선되었다. `memory.md`에서는 `/doctor prompt-audit`가 번들 `/claude-api` 스킬을 통해 실행된다고 설명한다.
  - **기타 `memory.md` 정리:** Windows `@path` 임포트는 `/` 구분자 필요, 200K 컨텍스트 기준 파일당 40,000자부터 `/status` 크기 경고 표시, `/CLAUDE.md`(파일시스템 루트)는 상위 탐색에서 제외.
- **Claude Platform / API 변경:**
  - **2026-11-30:** `claude-sonnet-4-5` Claude API 종료, `claude-opus-4-8`의 fast mode(`speed: "fast"`) 제거. (참고: `claude-opus-4-5`는 2027-01-22 종료 예정).
  - **2026-12-09:** Messages API(정식) 및 Managed Agents(베타)에 Async tools 출시.
  - **Fable/Mythos 5.2 문서 갱신:** `stop_details` 거부 범주에 `"cryptanalysis"`가 추가되었다.

출처:
- https://code.claude.com/docs/en/changelog.md
- https://code.claude.com/docs/en/memory.md
- https://code.claude.com/docs/en/settings.md
- https://platform.claude.com/docs/en/release-notes/overview.md
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
- https://platform.claude.com/docs/en/models/fable-5-2/migration-guide.md

## 3. TypeSafe / Jev

- **Jev 1.16 (`jev-1.16.0`) 출시:** LTSafe(24개월 장기 지원)가 도입되었으며 2026-12-31 UTC까지 입력 토큰 50% 할인($0.021/MTok, 표준 $0.042/MTok)이 공지되었다.

출처:
- https://docs.typesafe.ai/models

## 4. Google Antigravity (`agy`): 모델·CLI·규칙/스킬 로딩 기준

2026-12-17에 공식 엔드포인트(`antigravity.google`)를 직접 조회해 확인했다(모두 HTTP 200).

- **최신 모델 (`releases.json`, `docs/models.md`):**
  - 최신 모델 릴리스: **Gemini 4 Neon** (2026-11-18). 최대 512K 컨텍스트, `Low` / `Medium`(기본) / `High` / `Extra`(CLI에서는 `--effort xhigh` 또는 `--model gemini-4-neon-xhigh`) 지원.
  - 기타 제공 모델: **Gemini 4 Carbon**, **Gemini 4 Hydrogen**(`Low`/`Medium`/`High`/`Extra`), **Orchestrator**(플래너+실행기 조합), 파트너 모델 **Claude Sonnet 5.5 (thinking)** · **Claude Opus 5.5 (thinking)**. 모델 가용성은 요금제(Free/Google AI Plus, 유료 Google AI Pro, Google AI Ultra, Enterprise)에 따라 다르다.
- **공식 목록 기준 최신 공지 버전 (`releases.json`):**
  - Antigravity App(`hub`): `2.41.2` (2026-12-15)
  - Antigravity CLI(`cli`): `1.5.30` (2026-12-12)
- **규칙·지침 로딩 기준 (`docs/rules.md`):**
  - **워크스페이스/상위 폴더 (누적 로딩, 저장소 루트까지):** `<dir>/AGENTS.md`, `<dir>/GEMINI.md`, `<dir>/.agents/AGENTS.md`, `<dir>/.agents/GEMINI.md`, `<dir>/.agents/rules/*.md`(레거시 `.agent/rules/*.md`). `docs/rules.md`의 탐색 대상 목록에 `CLAUDE.md`는 포함되어 있지 않다. 또한 워크스페이스 하위 폴더의 파일을 읽거나 편집하는 것만으로 해당 하위 폴더의 규칙이 자동 로딩되지는 않는다.
  - **전역 규칙:** 단독 파일(`~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.gemini/config/AGENTS.md`, `~/.gemini/config/GEMINI.md`, 항상 활성, frontmatter 불필요) 및 모듈형 규칙(`~/.gemini/config/rules/*.md`, YAML frontmatter 필수).
  - **frontmatter 주의:** `rules/*.md`에 유효한 `trigger`(`always_on | model_decision | glob | manual`)가 없거나 camelCase 등 잘못된 값이면 **경고 없이 무시**된다. 20,000토큰 규칙 예산 적용.
- **스킬·플러그인 (`docs/skills.md`, `docs/plugins.md`):**
  - 기본 스킬 경로는 `.agents/skills/`(레거시 `.agent/skills/` 호환), 플러그인은 `~/.gemini/config/plugins/` 및 `agy plugin` 명령으로 관리.

출처:
- https://antigravity.google/llms.txt
- https://antigravity.google/api/releases.json
- https://antigravity.google/docs/models.md
- https://antigravity.google/docs/rules.md
- https://antigravity.google/docs/skills.md
- https://antigravity.google/docs/plugins.md
- https://antigravity.google/docs/changelog.md
