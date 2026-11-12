# Ticket 02 · Assistant service functions and the store

Feature: `assistant-connection` · Epic: `02-web-connection` · Size: M · Depends on: `02-web-connection/01-streaming-http-client`, `01-contract-and-service/06-stop-turn`

## Read first

- `docs/decisions/0015-assistant-contract.md` (every endpoint, Turn, Events, Headers)
- `docs/decisions/0013-web-app-architecture.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-connection/brief.md` (decisions 3, 4 and the "Given by the repo" row)
- `AGENTS.md` (rules 2, 9, 11, 12)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md`
- `apps/web/src/services/assistant/index.ts` (the stub), `apps/web/src/services/http/index.ts`
- `apps/web/src/stores/assistant.ts`, `assistant.types.ts`, their tests; `apps/web/src/stores/session.ts`, `apps/web/src/app.config.ts`
- `apps/web/src/shell/AssistantDock.tsx`, `AssistantConversation.tsx`, `AssistantComposer.tsx` (what reads the store today)

## Requirement

The store stops pretending and talks to the service through `services/assistant`.

**Session.** `app.config.ts` gains `organization.id` (`"northgate-health"`) and `user.id` and `user.role` (`"editor"`); `stores/session.ts` exposes them. Every assistant call sends `X-Organization-Id`, `X-User-Id` and `X-User-Role` from the session store.

**Service functions** in `apps/web/src/services/assistant/`, one per endpoint, typed by the ADR's shapes (types in a sibling `assistant.contract.ts`): `createConversation(origin)`, `listConversations()`, `getConversation(id)`, `sendTurn(id, body, signal)` returning the event iterable, `stopTurn(id, turnId)`, `health()`. The old `sendTurn` stub is replaced. No React.

**Store** (`stores/assistant.ts`), keeping the action names of `assistant-panel` where they exist:
- Turn shape = the ADR's Turn plus `local: { text }` for a question not yet accepted by the service. Conversation shape = the ADR's conversation (`id`, `title`, `origin`, `turns`, `createdAt`, `updatedAt`, `turnCount`) plus `remote: boolean` (false until created on the service).
- `newConversation(origin)`: local only, `remote` false, as before.
- `ask(conversationId, text, context)`: if the conversation is not `remote`, `createConversation` first (the server id replaces the local one everywhere: tabs, active); then appends a `pending` turn and calls `sendTurn`, consuming events into the turn: `turn` sets `id` and `seq`; `thinking` appends to `thinking`; `tool.started` pushes a step `{name, label, outcome: "running"}` (`running` is store-only), `tool.finished`/`tool.failed` complete it; `text` appends to `answer`; `sources` sets `sources`; `proposal` sets `proposal`; `done` sets `status` and `thinkingMs`; `error` sets `status` `failed` and `failure`. The title updates from the first question by the title rule (as the service does). `updatedAt` follows.
- A network error or a 503 from any assistant call sets `connection` to `"unavailable"`; any successful call sets it to `"connected"`; initial `"unknown"`. A turn whose send failed before the first event is stored with `status` `"failed"` and `failure` from the error; when the failure is the connection (network or 503 `assistant_unavailable` / `conversation_store_unavailable`) its `failure.code` is `"not_sent"`.
- `stop(conversationId)`: calls `stopTurn` for the pending turn and aborts the iterable's signal.
- `retry(conversationId, turnId)`: `ask` again with that turn's question and context (a new turn; the failed one stays).
- `loadConversations()`: replaces the list with the server's (local, non-remote conversations kept); `openConversation(id)` fetches `getConversation` when the conversation has no turns loaded.
- Persistence: browser storage keeps only `open`, `width`, open tab ids and the active id, under `titration.assistant.dock.<organization id>`; the previous key `titration.assistant.<organization name>` is removed on load. Conversations are not persisted.
- The `unavailable` turn status of `assistant-panel` disappears; its copy moves to ticket 06's rendering of `not_sent`.

**UI** touched only as much as the rename needs: the dock still renders question and answer and compiles; the working line, thought, status and bar come in tickets 03 to 06.

## Acceptance

1. Store tests with the service functions mocked: `ask` on a local conversation creates it first and replaces its id in tabs and active; events update the turn as listed (one test per event kind); `done` sets `answered`; `error` sets `failed` with `failure.code`; a thrown `network` error sets `failed` with `not_sent` and `connection` `"unavailable"`; a later success sets `"connected"`; `stop` calls `stopTurn` with the pending turn id; `retry` appends a new turn with the same text; `loadConversations` replaces remote conversations and keeps local ones.
2. Service function tests: each sends the three session headers; `sendTurn` yields the iterable from `stream`.
3. Persisted state round-trips only the dock keys; a stored `titration.assistant.Northgate Health` entry is gone after the store initialises.
4. `boundary.test.ts` passes; `pnpm --filter @titration/web check` and `test` are green; the app renders a conversation with an answered turn from mocked data (existing dock tests still pass).

## Constraints

- Layering: pages → store → service → one HTTP client (ADR 0013); services import no React.
- Vocabulary: Conversation, Assistant, Organization (rule 9); no "chat".
- No browser logging of any kind (rule 12).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any new visual state (tickets 03 to 06); the catalog and `getCatalog` (epic 04); the health probe loop (ticket 06).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
