# Ticket 02 · PostgreSQL conversation store

Feature: `assistant-strands-harness` · Epic: `03-conversations-in-postgresql` · Size: L · Depends on: `03-conversations-in-postgresql/01-postgres-under-aspire`, `01-assistant-answers/03-get-conversation`

## Read first

- `AGENTS.md` (rules 2, 11, 12, 13, 15)
- `.agents/skills/backend/SKILL.md` (infrastructure implements application interfaces; Organization scope)
- `services/assistant/src/conversation/` (the `ConversationStore` interface, the file-backed implementation, the harness adapter and its `session` option), `services/assistant/migrations/`, `services/assistant/src/config/`
- `services/assistant/README.md`, `.gitignore` entries for `.agent/sessions`
- `.claude/workflow/features/assistant-strands-harness/brief.md`, decision 4 (PostgreSQL; S3-type object store accepted if the harness cannot take a custom store)
- Strands TypeScript SDK session management (a `SessionManager` with a pluggable storage, `FileStorage` as the reference implementation to mirror) and the harness `session` option; the agreed rule: if the harness cannot be given a custom storage, pass a session manager built with the SDK to the underlying agent

## Requirement

Conversations and their messages are stored in PostgreSQL through a `ConversationStore` implementation that replaces the file-backed one. The harness resumes a conversation from the database: the session state the harness needs is kept in `conversation_state` keyed by (Organization, conversation), and the readable history in `conversations` and `messages` (one row per user turn and per Assistant reply, `seq` increasing). `GetConversation` reads from the database. The file-backed store, the `ASSISTANT_SESSIONS_DIR` setting, the `.agent/sessions` folder, its ignore rule and its README lines are removed.

When the database is unavailable, `POST /conversations/{id}/messages` answers 503 `{ "code": "conversation_store_unavailable" }` before calling the model, and `GET /conversations/{id}` answers 503 with the same code. Health keeps reporting `database`.

If the Strands harness cannot persist through a custom store at all (neither the harness option nor the SDK session manager with a custom storage), the implementer stops and reports `blocked: harness cannot take a custom session store`, with the evidence; the person then decides on the S3-type alternative. Do not implement the alternative in this ticket.

## Acceptance

1. Given Aspire runs with every resource healthy, when POSTing `Reply with exactly the word STORED.` to `/conversations/pg-1/messages` with the headers and waiting for `done`, then `select organization_id, user_id, count(*) from messages where conversation_id = 'pg-1' group by 1,2` returns one row `northgate-health | andy | 2`, and `conversations` has one row for (`northgate-health`, `pg-1`).
2. Given 1, when a second message `What single word did you reply with before? Answer with that word only.` is sent, then the deltas contain `STORED` and the message count is 4.
3. Given 2, when the `assistant` resource is restarted from the dashboard and `GET /conversations/pg-1` is called, then 200 with four messages in order and the second `text` containing `STORED`.
4. Given a GET with `X-Organization-Id: other-org`, then 404 `conversation_not_found`; given a POST from `other-org` to `pg-1`, then a new row in `conversations` for (`other-org`, `pg-1`) and the reply does not know `STORED`.
5. Given `postgres` is stopped and health shows `unavailable`, when POSTing to `pg-2` or GETting `pg-1`, then 503 `conversation_store_unavailable` and no `assistant.model_call` log line for `pg-2`.
6. Given the service folder, when listed after the above, then no `.agent/sessions` folder exists, `services/assistant/README.md` no longer mentions `ASSISTANT_SESSIONS_DIR`, and `ASSISTANT_SESSIONS_DIR` set in the environment is ignored.
7. Given the message text contains the sentence of 1, when the database rows are read, then `messages.text` holds it (storing content is the purpose; only logs must not) and `conversation_state` holds one row for (`northgate-health`, `pg-1`).

## Constraints

- All queries filter by `organization_id`; the store's methods take the Organization as their first argument.
- Writes of a turn (user message, assistant reply, state) happen in one transaction after the turn completes; a failed model call leaves the user message stored with no reply row, which is acceptable and must be stated in the report.
- No ORM; the driver chosen in ticket 01, parameterised queries only.
- The SSE contract, the `GET` response shape and the error codes of epic 01 do not change except for the new 503 code.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Listing or deleting conversations; retention; encryption at rest; the S3-type alternative.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (store tested against a fake client; handler with a fake store; e2e for 503 with the database setting pointing at a closed port).
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green; `cd apphost && aspire run` shows every resource Running and healthy.
- The report states which Strands component holds the session state and how it was pointed at the store.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
