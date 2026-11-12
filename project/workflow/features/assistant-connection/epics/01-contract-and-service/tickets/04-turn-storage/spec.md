# Ticket 04 · Turn storage and the turns endpoint

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Size: L · Depends on: `01-contract-and-service/03-conversations-create-and-list`

## Read first

- `docs/decisions/0015-assistant-contract.md` (Endpoints `POST /conversations/{id}/turns` and `GET /conversations/{id}`, Turn, Events, Persistence, Logs)
- `docs/decisions/0010-strands-harness-for-the-assistant.md`, `0011-postgresql-for-service-persistence.md`
- `AGENTS.md` (rules 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` (contract changes: grep every consumer first)
- `services/assistant/README.md`
- `services/assistant/src/conversation/` (send-message use case, `event-stream.ts`, `assistant-event.ts`, the `AssistantHarness` and `ConversationStore` interfaces, `infrastructure/`), `services/assistant/migrations/`
- `services/assistant/test/`

## Requirement

A turn is the unit the service stores and streams: one question, its answer and everything that happened in between.

- Migration `0004_turns.sql`: table `turns` with primary key (`organization_id`, `conversation_id`, `id`), `seq` (integer, unique per conversation), `user_id`, `question` (text), `context` (jsonb), `command` (jsonb, nullable), `answer` (text, default `''`), `thinking` (text, default `''`), `steps` (jsonb, default `[]`), `sources` (jsonb, nullable), `status` (text, one of `pending`, `answered`, `stopped`, `failed`), `failure` (jsonb, nullable), `thinking_ms` (integer, default 0), `started_at`, `ended_at` (nullable). The `messages` table is dropped by the same migration (no consumer outside this service; the repository has no deployment with data to keep). `conversation_state` stays.
- Use case `SendTurn` (command) at `POST /conversations/{id}/turns`, body `{text, context: {page: {path, label}, item?: {id, kind}}, command?: {name}}` validated at the edge (`text` 1 to 20000 characters; `invalid_body` otherwise); headers `X-Organization-Id`, `X-User-Id`, `X-User-Role` required. A conversation that does not exist is created on this turn (origin = the context page). The turn row is inserted with `status` `pending` and `seq` = previous + 1 before the stream starts; the stream begins with `event: turn` `{id, seq}`; `text` events stream the answer; `done {status: "answered", thinkingMs}` is sent after the row is updated in one transaction with the answer, `status` `answered`, `ended_at`, and the conversation's `title` (title rule, first turn only) and `updated_at`. A model failure updates the row to `status` `failed` with `failure {code, message}` and sends `error` last. In this ticket `thinking` stays `''`, `steps` `[]`, `sources` `null`, `thinkingMs` 0, and `command` is stored as given with `policy` `null` (ticket `04-commands/02-run-a-command` resolves it); `tool.*` events keep their current shape.
- `POST /conversations/{id}/messages` is removed, with its request class, tests and README section. The e2e tests move to `/turns`.
- `GET /conversations/{id}` answers `{id, title, origin, createdAt, updatedAt, turns: [Turn]}` with the Turn shape of the ADR, `seq` order; `turnCount` in the list counts `turns` rows.
- The harness session state keeps working across turns (the existing `conversation_state` round trip), so a second turn in the same conversation has the first one as context.
- The `assistant.turn` log line's `turnId` is now the turn row id.
- `services/assistant/README.md`: `/turns` replaces `/messages`, the Turn shape, the events as they exist after this ticket, the `turns` table.

## Acceptance

1. `POST /conversations/{id}/turns` with a valid body (e2e, harness stubbed to emit two `text` deltas) streams `turn`, two `text`, `done` with `"status":"answered"`; afterwards `GET /conversations/{id}` shows one turn with `seq` 1, the question, the joined answer, `status` `answered`, `thinking` `""`, `steps` `[]`, `sources` `null`, `startedAt` and `endedAt`.
2. A second turn in the same conversation gets `seq` 2 and the stub receives the prior session state.
3. A turn whose stubbed model call fails streams `turn` then `error`; the stored turn has `status` `failed` and `failure.code`.
4. Missing `X-User-Role` answers 400 `missing_header`; `POST /conversations/{id}/messages` answers 404.
5. Without a database `POST .../turns` answers 503 `conversation_store_unavailable` before any model call.
6. `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green; the README has no `/messages`.

## Constraints

- One transaction per turn end (README, Database); every query filters by `organization_id`.
- `done` only after the row is stored (ADR 0015).
- Handler named `SendTurn`; thin controller; validation at the edge; errors `{code, message, correlationId}`.
- No text in logs (rule 12).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `thinking`, step labels and durations, `sources` (ticket 05); Stop (ticket 06); command resolution and policies (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
