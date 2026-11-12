# Ticket 05 · Thinking, steps and sources events

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Size: M · Depends on: `01-contract-and-service/04-turn-storage`

## Read first

- `docs/decisions/0015-assistant-contract.md` (Events, Turn, Reasoning)
- `docs/decisions/0010-strands-harness-for-the-assistant.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-connection/brief.md` (decisions 3 and 4)
- `AGENTS.md` (rules 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md` (Configuration: `ASSISTANT_MODEL_EFFORT`)
- `services/assistant/src/conversation/infrastructure/` (the Strands adapter: how model events become `AssistantEvent`s), `services/assistant/src/conversation/assistant-event.ts`, `services/assistant/src/conversation/tools/README.md`
- `.agents/skills/backend/SKILL.md` and the `claude-api` skill if the model's reasoning stream needs to be enabled in the harness

## Requirement

The stream and the stored turn carry what the Assistant did, not only what it said.

- **Thinking.** The adapter asks the model to reason at the configured effort (the harness's or the Anthropic SDK's thinking option, whichever ADR 0010's harness exposes) and forwards each reasoning delta as `event: thinking` `{delta}`. The deltas are concatenated into the turn's `thinking`. `thinkingMs` is the time from the first `thinking` or the turn start to the first `text` delta, in milliseconds, 0 when no reasoning was emitted. When the model emits no reasoning there are no `thinking` events and `thinking` is `""`; nothing is synthesised.
- **Steps.** `tool.started` gains `label`: the tool's plain-words label from its registration (local tools and the catalog) or, for an MCP tool without one, its name; `tool.finished` and `tool.failed` gain `durationMs`. Each tool call is appended to the turn's `steps` as `{name, label, durationMs, outcome}` (`ok` or `failed`).
- **Sources.** A local tool can return, beside its result, a `sources` object `{run?, dataMode, dataAsOf?}`; the adapter emits `event: sources` with it, at most once per turn (the last wins) and only when a tool returned one; it is stored in the turn's `sources`. No tool exists yet that returns one; a test double does.
- `done` carries `thinkingMs`; `GET /conversations/{id}` returns `thinking`, `steps`, `sources`, `thinkingMs` as stored.
- The `assistant.turn` log line carries `thinkingMs`. The thinking text appears in no log line.
- The tools README documents `label` and the optional `sources` return.

## Acceptance

1. E2e with the harness stubbed to emit two reasoning deltas, one tool call and two text deltas: the stream has `thinking` ×2, `tool.started` with `label`, `tool.finished` with a numeric `durationMs`, `text` ×2, `done` with `thinkingMs` > 0; the stored turn has the joined `thinking`, one step with `outcome` `ok`, `thinkingMs` > 0.
2. E2e with a stubbed tool returning `sources: {dataMode: "de-identified sample", dataAsOf: "2026-10-06T04:12:00Z"}`: one `sources` event with exactly that object; stored on the turn.
3. E2e with the stub emitting no reasoning and no tool: no `thinking`, no `tool.*`, no `sources` events; stored `thinking` `""`, `steps` `[]`, `sources` `null`, `thinkingMs` 0.
4. A unit test on the adapter asserts that a real model stream with reasoning blocks maps to `thinking` events (fixture of the SDK's event shape).
5. No log line contains the reasoning text (asserted on a captured logger).
6. `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.

## Constraints

- Event names exactly as the ADR; add fields, do not rename (backend skill).
- Never invent sources or thinking (brief decision 3).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Stop (ticket 06); the catalog, commands, proposals (epic 04); any real data tool.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
