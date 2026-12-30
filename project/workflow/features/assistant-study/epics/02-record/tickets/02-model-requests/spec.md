# Ticket 02 · Every time the Assistant stops to think is recorded

Feature: `assistant-study` · Epic: `02-record` · Size: L · Depends on: `02-record/01-record-store`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `src/providers/anthropic/observed-anthropic.ts:147-383`, `src/providers/openai/observed-openai.ts:354-930`, `src/providers/google/observed-google-model.ts:159-260` (where the request sent and the stream are seen, and where `modelRequest` is reported)
- `src/telemetry/invocation-context.ts:59-100` (the turn, agent and instance of a request)
- `src/conversation/infrastructure/harness-agent-factory.ts:483-489, 559-565`, `delegate-tool.ts:189-205`, `document-reader-tool.ts:359-366`, `workbook-reader.ts:88` (agents the Assistant hands work to)
- `src/conversation/infrastructure/model-history.ts` (why thinking is left out of the restored history; it must still be recorded when returned)

## Requirement

At the point where each provider client reports a request to telemetry, also report it to the record with its content: the system prompt and tool definitions when they differ from the previous request of the same agent instance in the turn, the messages this request added, the thinking the provider returned (text when readable, nothing when signed or opaque), the text answered and the tools it asked for. It holds for the three providers and for every agent: the Assistant, an agent it hands work to (with the call that handed it over) and the readers of documents. Each request also records what filled its context, in tokens estimated from sizes in proportion to the provider's own input count: instructions, tool definitions, questions and answers, tool results, documents.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After a question that uses a tool, the record holds at least two requests for it, in order, the first with instructions and tool definitions, the later ones with only what was added.
2. A question that reads an attached document records the requests of the reader under the call that handed it the work.
3. For each request the five parts of the context add up to its input tokens.
4. A provider that returns no readable thinking leaves the thinking empty and the request is still recorded.

## Constraints

- The record is the one place that holds content (the new ADR). The content-free tests of telemetry and tracing keep passing unchanged: `src/telemetry/content-free-tracing.spec.ts`, `content-free-span-processor.spec.ts`, `telemetry-lines.spec.ts`, `jsonl-assistant-telemetry.spec.ts`.
- No change to what is sent to a provider and no extra request.
- The provider boundary of ADR 0041 holds: no provider SDK type leaves `src/providers/`.
- Images in a request are replaced by the existing marks before storing.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Tool inputs and results (ticket 03).
- Showing any of it (epics 03 and 05).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
