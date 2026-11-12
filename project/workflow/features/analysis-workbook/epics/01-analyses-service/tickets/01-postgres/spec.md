# Ticket 01 · PostgreSQL for titration

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 13, 14)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md`
- `docs/decisions/0011-postgresql-service-persistence.md`, `docs/decisions/0014-titration-service.md`
- `services/titration/README.md`, `services/titration/Titration.Api/Program.cs`, `Titration.Api/Health/`, `Titration.Infrastructure/InfrastructureServiceCollectionExtensions.cs`, `Titration.Api/Observability/`
- `services/assistant/migrations/`, `services/assistant/src/database/infrastructure/` (the migration runner and health pattern to mirror)
- `apphost/apphost.cs`, `apphost/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, sections Decisions (1) and Contract

## Requirement

`services/titration` can keep its own data in PostgreSQL, as ADR 0011 describes, the way `services/assistant` already does:

- Aspire adds the database `titration` to the existing `postgres` resource and the `titration` project references it under the connection name `titration` and waits for it; `apphost/README.md` gains the row.
- The service reads the connection string `ConnectionStrings:titration` (environment variable `ConnectionStrings__titration`) through typed configuration. Without it the service starts exactly as today.
- An in-house migration runner in `Titration.Infrastructure` applies the plain SQL files of `services/titration/migrations/` in file-name order, each once, recorded in a `schema_migrations` table (`name`, `applied_at`); it runs at start-up and, when the database is unreachable then, retries every 10 seconds until it succeeds. The folder exists in this ticket with its README line; the first migration arrives with the next ticket.
- `GET /health` reports `"database": "available"` or `"unavailable"` when a connection string is configured, and no `database` field when none is; `status` stays `ok` either way (the service degrades, it does not die).
- A shared way for any endpoint that needs the database to answer 503 `{ code: "database-unavailable", message, correlationId }` when it is not configured or unreachable. No endpoint uses it yet in this ticket; the test proves it through a test-only endpoint or a handler test.
- Structured log lines named `titration.database` with the status change (`available`, `unavailable`) and the number of migrations applied; never the connection string or password.
- `services/titration/README.md` documents the variable, the migrations folder, the health field and the 503 code.

## Acceptance

1. Given `ConnectionStrings__titration` points at a reachable PostgreSQL with an empty `titration` database, when the service starts, then `GET /health` answers 200 with `"database":"available"` and the database holds the `schema_migrations` table.
2. Given the same, when PostgreSQL stops, then within 30 seconds `/health` answers `"database":"unavailable"` with `"status":"ok"`; when it starts again, `/health` goes back to `available` without restarting the service.
3. Given no `ConnectionStrings__titration`, when the service starts, then `/health` answers 200 without a `database` field and the home endpoints keep answering as before.
4. Given the service, when the console log is read, then the `titration.database` lines carry the status and never a password.
5. Given `cd apphost && aspire run`, then the dashboard shows `postgres` with databases `assistant` and `titration`, `titration` Running after `postgres`, and its health answering `available`.

## Constraints

- Plain SQL migrations, name order, each applied once (ADR 0011); no EF Core, no ORM; Npgsql only.
- Typed configuration, warnings as errors, records, `CancellationToken` everywhere (skill `backend`).
- Resource names equal folder or database names in Aspire; `WithReference` and `WaitFor`; the skill's README row format.
- No PHI, no secret in logs, traces or fixtures (rule 12).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any table beyond `schema_migrations`, any seed, any `/analyses` endpoint (next tickets).
- Changing how Home reads its sample.
- Moving the assistant's runner to a shared package (one consumer each; ADR 0004).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: runner applies in order and once, health with and without configuration, 503 shape.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
