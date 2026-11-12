# Ticket 01 · Contract ADR

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Size: S · Depends on: none

## Read first

- `docs/modules/00-shell/assistant-connection/brief.md` (Scope, Contracts and data)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-connection/brief.md` (decisions 1 to 5 and the "Given by the repo" row)
- `AGENTS.md` (rules 3, 9, 11, 12, 13)
- `.agents/skills/commit-and-pr/SKILL.md` (how an ADR is numbered and indexed)
- `docs/decisions/README.md` and the format of `docs/decisions/0013-web-app-architecture.md` and `0014-titration-service.md`
- `docs/decisions/0010-strands-harness-for-the-assistant.md`, `0011-postgresql-for-service-persistence.md`
- `services/assistant/README.md` (the contract that exists today: `/messages`, events, headers, error codes)

## Requirement

`docs/decisions/0015-assistant-contract.md`, status Proposed, in the repository's ADR format, plus its row in `docs/decisions/README.md` and the removal of "API contracts between the services and the web app" from that README's open list as far as the Assistant is concerned. The ADR fixes, exactly, what the tickets of this feature build. It writes down these decisions; it does not reopen them:

**Headers**, on every request: `X-Organization-Id` (required; the caller's Organization), `X-User-Id` (required), `X-User-Role` (required for `GET /catalog` and `POST .../turns`; `viewer` or `editor`), `X-Correlation-Id` (optional; the service creates one when absent). Every response carries `X-Correlation-Id`. The web app sends the first three from its session configuration until identity exists (ADR 0014).

**Errors** before a stream and on every non-streaming endpoint: JSON `{"code","message","correlationId"}` with a stable snake_case code and a plain message. Existing codes stay (`missing_header`, `invalid_conversation_id`, `invalid_body`, `assistant_unavailable`, `conversation_store_unavailable`, `conversation_not_found`); new ones: `turn_not_found`, `turn_not_running`, `command_not_found`, `command_not_allowed`.

**Endpoints** (`id` rules as today):
- `POST /conversations` body `{"origin":{"path","label"}}` → 201 `{id, title: "New conversation", origin, createdAt, updatedAt}`. The service generates the id.
- `GET /conversations` → 200 `{"conversations":[{id, title, origin, createdAt, updatedAt, turnCount}]}` for the caller's Organization, newest `updatedAt` first, at most 200.
- `GET /conversations/{id}` → 200 `{id, title, origin, createdAt, updatedAt, turns: [Turn]}` in `seq` order.
- `POST /conversations/{id}/turns` body `{"text", "context":{"page":{"path","label"},"item"?:{"id","kind"}}, "command"?: {"name"}}` → SSE stream (events below). Replaces `POST /conversations/{id}/messages`, which is removed.
- `POST /conversations/{id}/turns/{turnId}/stop` → 202 `{"status":"stopped"}`; 404 `turn_not_found`; 409 `turn_not_running`.
- `GET /catalog?page=<page kind>` → 200 `{"commands":[{name, label, description, policy}], "starters":[{command, text}]}` filtered by page kind, the caller's role and the sample flag. Page kinds are the sidebar entry keys: `home`, `analyses`, `reports`, `cds`, `tasks`, `sources`, `transforms`, `monitoring`, `explore`, `admin`.

**Turn** `{id, seq, question, context, command: {name, policy} | null, answer, thinking, steps: [{name, label, durationMs, outcome: "ok" | "failed"}], sources: {run?, dataMode, dataAsOf?} | null, status: "pending" | "answered" | "stopped" | "failed", failure: {code, message} | null, thinkingMs, startedAt, endedAt | null}`.

**Events** of the turn stream, in this order where they occur: `turn {id, seq}` first; `command {name, policy}` when the turn runs a command; `thinking {delta}` zero or more; `tool.started {name, label}`, then `tool.finished {name, durationMs}` or `tool.failed {name, durationMs, error}`; `text {delta}` zero or more; `sources {run?, dataMode, dataAsOf?}` at most once, only when a tool returned data with its origin; `proposal {title, summary}` at most once, only for a `proposes` command; `done {status: "answered" | "stopped", thinkingMs}` last, sent once the turn is stored; or `error {code, message}` last, after which the turn is stored as `failed`. Existing error codes of the stream stay.

**Title rule**: "New conversation" until the first turn, then the question's first words, whitespace collapsed, cut at 40 characters on a word boundary when possible, "…" appended when cut.

**Persistence** (ADR 0011): `conversations` gains `title` and `origin`; `turns` replaces `messages` (one row per turn: question, answer, thinking, steps as JSON, sources as JSON, status, failure, command, timings); `conversation_state` stays. `commands` holds the catalog: `organization_id` (`*` for product defaults), `name`, `label`, `description`, `policy` (`answers` | `proposes` | `does`), `pages` (JSON list of page kinds or null for every page), `roles` (JSON list), `sample` (boolean), `starter` (text or null). Every primary key starts with `organization_id`.

**Logs**: one `assistant.turn` JSON line per turn with `correlationId`, `organizationId`, `conversationId`, `turnId`, `command` (name or null), `durationMs`, `thinkingMs`, `outcome` (`answered` | `stopped` | `failed`), `errorCode` when failed. Never the question, the answer or the thinking.

**Reasoning**: the service asks the model to reason at the configured effort and streams what the model emits as `thinking`; when the model emits nothing the turn has an empty `thinking` and no `thinking` events. Nothing is invented.

**Sample commands**: `ASSISTANT_SAMPLE_COMMANDS=true` makes the rows flagged `sample` visible in `GET /catalog` and runnable; absent or `false` they are neither. Aspire sets it for development.

The ADR also records why `/messages` is replaced (no consumer outside the repository; a turn is more than a message) and that the proposal event is rendered in the conversation only until Analysis renders proposals in the page (pending row 13).

## Acceptance

1. `docs/decisions/0015-assistant-contract.md` exists with the sections the other ADRs use (Context, Decision, Consequences, status Proposed, date 2026-10-20) and every item above, verbatim where a name, path, code or field is given.
2. `docs/decisions/README.md` lists ADR 0015 and its open-items line no longer counts the Assistant contract as open.
3. `pnpm check` at the repository root is green (the docs change breaks nothing).

## Constraints

- English. Vocabulary: Assistant, Conversation, Organization (rule 9); "turn" for one question and its answer.
- No code in this ticket; the service and the web app change in later tickets against this ADR.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change under `services/` or `apps/`; the README of the service (ticket 04 of this epic).

## Definition of done

- The ADR and the README row exist as described; `pnpm check` is green.
- No TODOs, no open questions left in the ADR.
- Nothing committed; the report lists the files touched.
