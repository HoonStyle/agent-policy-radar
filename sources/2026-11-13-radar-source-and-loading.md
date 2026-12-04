# Radar 소스·로딩 안내 정비 — 2026-11-13

- Claude Code의 [현재 메모리 문서](https://code.claude.com/docs/en/memory#claude-isnt-following-my-claudemd)를 확인했다. `/context all`의 Memory files는 시작 시 로딩 확인에 사용하며, 하위 지침의 지연 로딩은 `Loaded` 표시나 해당 세션 근거로 별도 확인한다. 목록 부재를 모든 지침의 비로딩 증거로 쓰지 않는다. 다른 하네스로 일반화하지 않는다.
- [Fable/Mythos5.2 prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md), [공동 migration](https://platform.claude.com/docs/en/models/fable-5-2/migration-guide.md), [GPT6.1Terra 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.1-terra.md)를 추적 목록에 추가해39→42개가 됐다. 기존 항목과 모델 기본값은 유지한다.
- Fable 문서의 Messages API 조건과 하네스 관리 대화를 구분하고, Terra의 API 도구 호출 조건을 Astra/Sol에서 추정하지 않는다. 등록은 모델 접근권·성능·모든 수집 경로 성공을 뜻하지 않는다. 앞선 검토에서 웹 도구 본문 조회는 성공했으나 별도 Python Fable 조회는403이었다.
- 최초 게시일이 없는 rolling문서를 모델 출시일로 날짜 확정하지 않는다. 공개 지침 확인을 로컬 모델 행동 개선 실측으로 표현하지 않는다.
