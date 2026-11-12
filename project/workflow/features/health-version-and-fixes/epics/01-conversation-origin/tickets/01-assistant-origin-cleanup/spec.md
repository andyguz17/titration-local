# Ticket 01 · Remove Conversations without an origin

Feature: `health-version-and-fixes` · Epic: `01-conversation-origin` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 15)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md` (migrations, tests, `test:e2e`)
- `services/assistant/migrations/` (format of `0003_conversation_title_origin.sql`, `0004_turns.sql`, `0013_selection_starters.sql`; how migrations are applied at start-up)
- `services/assistant/src/conversation/conversation.ts` (`origin: ConversationOrigin | null`, "Null only for Conversations stored before origins existed")
- `services/assistant/src/conversation/infrastructure/postgres-conversation-store.ts` and its `.spec.ts` (the `origin: null` cases)
- `docs/decisions/0018-assistant-contract.md` (origin in the contract)

## Requirement

The Assistant service guarantees that every Conversation has an origin. A new migration `0014_conversation_origin_required.sql` deletes every row of `conversations` whose `origin` is null together with everything that references it (turns, messages, state, and any other table keyed by the conversation id), then makes the `origin` column `not null`. The domain and store types stop admitting a null origin, and the comment that explained the exception disappears with it. `GET /conversations` and `GET /conversations/{id}` therefore always carry an origin.

## Acceptance

1. Given an Assistant database with two Conversations, one with an origin and one with `origin` null (the second with turns), when the service starts and applies its migrations, then the origin-less Conversation and its dependent rows are gone, the other is intact, and `\d conversations` shows `origin | jsonb | not null`.
2. Given a migrated database, when a row is inserted into `conversations` with `origin` null, then PostgreSQL rejects it with a not-null violation.
3. Given the migrated service, when `GET /conversations` is called, then every item has `origin.path` and `origin.label`.
4. The store's `origin: null` test cases are replaced by cases that assert the origin is always present; the service's unit and e2e suites are green.

## Constraints

- Migration numbering and style follow the existing files; it must be idempotent on a database that already has no null rows (it runs on the sandbox, where none exist).
- Delete dependents before parents, in one transaction, so a failed migration leaves the database untouched.
- Log one structured line with the number of Conversations removed (no titles, no content).
- Vocabulary: Conversation, Organization (rule 9). No "chat".
- The HTTP contract shape does not change; only the nullability promise does. Update `docs/decisions/0018-assistant-contract.md` only if it states the null case (it does not today).

## Out of scope

- Backfilling an origin for legacy rows.
- Any change in `apps/web`.
- Touching the `/health` of the service (ticket `03-service-health/02-assistant-health-version`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` and `pnpm --filter @titration/assistant test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
