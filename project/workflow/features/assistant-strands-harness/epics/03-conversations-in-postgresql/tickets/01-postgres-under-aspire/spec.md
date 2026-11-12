# Ticket 01 · PostgreSQL under Aspire

Feature: `assistant-strands-harness` · Epic: `03-conversations-in-postgresql` · Size: L · Depends on: `01-assistant-answers/02-send-message-stream`

## Read first

- `AGENTS.md` (rules 5, 11, 12, 14, 15)
- `.agents/skills/aspire-apphost/SKILL.md` (`aspire add postgres`, containers need Docker, `WithReference`, secrets as parameters, README row), `.agents/skills/backend/SKILL.md` (typed configuration, Organization scope)
- `docs/decisions/0006-aspire-for-local-orchestration.md`
- `apphost/apphost.cs`, `apphost/README.md`
- `services/assistant/src/config/`, `src/health/`, `services/assistant/README.md`
- Aspire PostgreSQL hosting integration docs (the `AddPostgres(...).AddDatabase(...)` shape, fixed host port, `ConnectionStrings__<name>` injection, data volume)

## Requirement

The AppHost gains a PostgreSQL container resource `postgres` with a database `assistant`, a fixed host port `5432` documented in `apphost/README.md`, a persistent data volume so data survives `aspire run` restarts, and the password as a secret parameter. The `assistant` resource references the database (`.WithReference(assistantDb)`), without `WaitFor`, because the Assistant must start even when the database is down. `apphost/README.md` says that this resource needs Docker.

The Assistant reads the connection string from typed configuration (`ConnectionStrings__assistant` as Aspire injects it, or `ASSISTANT_DATABASE_URL` when run alone; absent means "not configured"). On start-up it applies the schema migrations from `services/assistant/migrations/` (plain SQL files applied in order, tracked in a `schema_migrations` table): `conversations (organization_id text, id text, user_id text, created_at timestamptz, primary key (organization_id, id))` and `messages (organization_id text, conversation_id text, seq integer, role text, text text, created_at timestamptz, primary key (organization_id, conversation_id, seq))` plus a table for the harness's session state as the store in ticket 02 needs it (`conversation_state (organization_id, conversation_id, state jsonb, updated_at)`). Migrations are idempotent; a failed connection at start-up logs one warning line `assistant.database` with `status` `unavailable` and the service keeps running; a probe every 15 seconds (configurable, same setting as the MCP probe or its own) updates the status, logged once per change.

`GET /health` gains `database: "available" | "unavailable"` (absent when not configured). Nothing reads or writes conversations in the database yet (ticket 02).

## Acceptance

1. Given Docker runs and `cd apphost && aspire run`, when the dashboard is open, then resources `postgres` and `assistant` are Running and `GET /health` answers `"database":"available"`.
2. Given 1, when `docker exec <postgres container> psql -U postgres -d assistant -c "\dt"`, then tables `conversations`, `messages`, `conversation_state` and `schema_migrations` are listed.
3. Given the `postgres` resource is stopped from the dashboard, when health is polled, then within 30 seconds `"database":"unavailable"` with `"status":"ok"`, and the assistant stays Running; when started again, within 30 seconds `available`.
4. Given `aspire run` is stopped and started again, when `\dt` is run again, then the tables are still there without re-creating them (`schema_migrations` has the same rows).
5. Given `pnpm --filter @titration/assistant dev` alone without a database setting, when `GET /health`, then no `database` field.
6. Given the assistant logs, when searched for the password, then it is not found.

## Constraints

- No literal connection string, host, port or password in code; the password is an Aspire secret parameter.
- Migrations are SQL files in the service, applied by the service itself at start-up through a small runner in infrastructure; no ORM is introduced in this ticket (the driver only, for example `pg`; state the choice in the report).
- Every table carries `organization_id` as the first column of its primary key.
- The data volume name and port are documented in `apphost/README.md` and `services/assistant/README.md`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Storing conversations (ticket 02), the ADR (ticket 03), any other service using the database, backups, production hosting.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (the migration runner is unit-tested against a fake client; health with a fake probe).
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green; `cd apphost && aspire run` shows every resource Running and healthy.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
