# Ticket 01 · The store of the record and its switch

Feature: `assistant-study` · Epic: `02-record` · Size: L · Depends on: none

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `docs/decisions/0052-a-record-with-content-to-study-the-assistant.md`, `docs/decisions/0011-postgresql-for-service-persistence.md`
- `services/assistant/migrations/` (the latest is `0033`), `src/database/infrastructure/schema-migrations.ts`
- `src/conversation/assistant-telemetry.ts` (the port to sit beside) and `src/conversation/conversation.module.ts:134-144` (how it is provided)
- `src/conversation/infrastructure/postgres-conversation-store.ts` (how a store scopes by Organization)
- `src/config/app-config.ts:83-131, 609-722` and `app-config.spec.ts` (how a setting is added)
- `src/health/`

## Requirement

Add the port `StudyRecord` beside `AssistantTelemetry` and its PostgreSQL adapter, with a migration for its tables. The record keeps, per Organization and Conversation: a question (the turn: its id, the person, what was asked, when it started and ended, how it ended, whether the person deleted its Conversation), each request to the model (agent, agent instance, the agent that handed the work over when there is one, provider, model, start, duration, time thinking, stop reason, outcome, the token buckets, and its content: what this request added to what was sent before, the thinking returned, the text answered) and each tool call (agent, the request it followed, name, source, start, duration, ok or failed, and its content: input, result, error). Two settings: `ASSISTANT_STUDY_RECORD` (true or false, default false) and `ASSISTANT_STUDY_RETENTION_DAYS` (1 to 3650, default 90). When the record is off the provided port does nothing and no row is written. `GET /health` gains `study: {record: "on" | "off", retentionDays, questions}` where `questions` is the number of recorded questions.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET http://localhost:3300/health` answers `study.record` `"on"`, `study.retentionDays` 90 and a number in `study.questions`.
2. Every table of the record has the Organization as the first column of its primary key.
3. With `ASSISTANT_STUDY_RECORD` unset the service starts and `study.record` is `"off"`.
4. A value of `ASSISTANT_STUDY_RETENTION_DAYS` outside 1 to 3650 stops the service at start with a message that names the setting.

## Constraints

- The record is the one place that holds content (the new ADR). The content-free tests of telemetry and tracing keep passing unchanged: `src/telemetry/content-free-tracing.spec.ts`, `content-free-span-processor.spec.ts`, `telemetry-lines.spec.ts`, `jsonl-assistant-telemetry.spec.ts`.
- A request stores what it added, never the whole history again: the size of a long question must grow with what was new.
- A write of the record never fails or delays a turn: an error is logged once by its code, with no content, and the turn goes on.
- Pictures are never stored: reuse the marks of `src/conversation/infrastructure/turn-session-storage.ts:55-111`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Calling the port from the harness (tickets 02 and 03).
- Reading the record (epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
