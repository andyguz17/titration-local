# Ticket 03 · Conversations: create and list

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Size: M · Depends on: `01-contract-and-service/02-correlation-and-turn-logs`

## Read first

- `docs/decisions/0015-assistant-contract.md` (Endpoints `POST /conversations` and `GET /conversations`, Title rule, Persistence)
- `docs/decisions/0011-postgresql-for-service-persistence.md`
- `AGENTS.md` (rules 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md` (Database)
- `services/assistant/migrations/0001_conversations.sql`, `0002_message_user.sql`, `services/assistant/src/database/infrastructure/schema-migrations.ts`
- `services/assistant/src/conversation/infrastructure/postgres-conversation-store.ts`, `services/assistant/src/conversation/get-conversation/`, the `ConversationStore` interface
- `services/assistant/test/` (how the e2e tests run with and without a database)

## Requirement

A conversation can be created before its first question and listed for its Organization.

- Migration `0003_conversation_title_origin.sql`: `conversations` gains `title` (text, not null, default `'New conversation'`) and `origin` (jsonb, nullable for rows that exist). Applied by the existing runner.
- Use case `CreateConversation` (command): `POST /conversations` with `{"origin":{"path","label"}}` validated at the edge (`invalid_body` otherwise), headers `X-Organization-Id` and `X-User-Id` required. The service generates the id (UUID), stores the row with `title` `"New conversation"`, the origin and the creating user, and answers 201 `{id, title, origin, createdAt, updatedAt}`.
- Use case `ListConversations` (query): `GET /conversations` answers `{"conversations":[{id, title, origin, createdAt, updatedAt, turnCount}]}` for the caller's Organization only, newest `updatedAt` first, at most 200 rows. `turnCount` counts the stored Assistant replies today (the `turns` rows from ticket 04 onwards).
- Sending the first message to a conversation created this way, or to an id that does not exist yet (the existing behaviour, a conversation created on its first message), sets `title` by the title rule and updates `updatedAt`. `GET /conversations/{id}` includes `title` and `origin`.
- Without a database both endpoints answer 503 `conversation_store_unavailable`.
- `services/assistant/README.md` documents both endpoints and the title rule.

## Acceptance

1. `POST /conversations` with a valid body answers 201 with the five fields, `title` `"New conversation"`, and a second POST gives a different id.
2. `POST /conversations` with `{}` answers 400 `invalid_body`; without `X-Organization-Id` 400 `missing_header`.
3. `GET /conversations` lists the created conversation first with `turnCount` 0; with another `X-Organization-Id` the list is empty.
4. After a message is sent to the conversation (e2e with the harness stubbed), `GET /conversations/{id}` and the list show the title cut at 40 characters on a word boundary with "…" for a long question, and the whole question for a short one.
5. Unit tests cover the title rule (short, long cut on a space, long without spaces cut at 40, whitespace collapsed); e2e tests cover 1 to 4 against a database when one is configured and the 503 without one, in the way the existing tests do.
6. `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.

## Constraints

- Every query filters by `organization_id` (ADR 0011); the primary key order is unchanged.
- Handler names from the brief's action catalog style: `CreateConversation`, `ListConversations`.
- Vocabulary: Conversation, Organization (rule 9). No text in logs (rule 12).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The `turns` table and `/turns` (ticket 04); Stop; the catalog; deleting or renaming.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
