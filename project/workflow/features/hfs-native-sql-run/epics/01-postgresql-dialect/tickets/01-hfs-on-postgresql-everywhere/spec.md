# Ticket 01 · HFS on PostgreSQL everywhere

Feature: `hfs-native-sql-run` · Epic: `01-postgresql-dialect` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 12, 13, 14, 20)
- `.agents/skills/aspire-apphost/SKILL.md`, `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md`
- `apphost/apphost.cs:78-96` (the HFS container: `HFS_STORAGE_BACKEND=sqlite`, `HFS_DATABASE_URL=/data/fhir.db`), `apphost/PostgresHosting.cs`, `apphost/README.md` (line 32)
- `infra/compose/compose.yaml:50-66` and `infra/compose/postgres/init-databases.sql:13`: how the Compose stack already runs HFS on PostgreSQL (own database and role); mirror it
- `services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs` (`LoadedHfs`, line 357) and `services/titration/Titration.Tests/Sources/Impact/HieEngineImpactIntegrationTests.cs:96,118`: the two fixtures that start a real HFS container
- `docs/decisions/0011-postgresql-for-service-persistence.md` (one database per service), `docs/decisions/0023-ci-release-and-compose-stack.md` point 4
- `services/titration/README.md` line 89

## Requirement

HFS stores its data in PostgreSQL in every place this repository starts it for Titration, as the Compose stack already does:

1. **Aspire.** The `hfs` container runs with `HFS_STORAGE_BACKEND=postgres` against its own database on the apphost's PostgreSQL server (one database per service, ADR 0011), with the connection built from Aspire's own resources and parameters, never a literal password. HFS waits for that database. The HFS volume stays for what HFS still writes to disk (`HFS_BULK_SUBMIT_OUTPUT_DIR`). `--Hfs:Image` and `--Hfs:ImageTag` keep working.
2. **Integration tests that start a real HFS** (`HfsViewsIntegrationTests`, `HieEngineImpactIntegrationTests`) start it on PostgreSQL, with a PostgreSQL container of the test's own, so they exercise the backend the product runs on.
3. The image tag stays `0.2.10` in this ticket (ticket `05-release-pin-and-measure/01-pin-hfs-release` moves it); nothing here may depend on a newer HFS.
4. `apphost/README.md` and `services/titration/README.md` say PostgreSQL where they say SQLite for HFS's storage.

## Acceptance

1. Given the stack is up, the environment of the HFS container holds `HFS_STORAGE_BACKEND=postgres`.
2. Given the stack is up and the sample is loaded, `Patient?_summary=count` in HFS is above 0 and titration's data shape lists `Patient` with the same count.
3. Given the stack is stopped and started again on the same volumes, the count of acceptance 2 is unchanged (the data lives in the PostgreSQL volume).
4. The two integration test classes pass, and their HFS runs on PostgreSQL.

## Constraints

- One database per service (ADR 0011): HFS gets a database of its own on the same server, not a schema of titration's.
- No secret in a file: the password is an Aspire parameter, as the others are.
- Do not change `infra/compose/compose.yaml` in this ticket.
- `apphost/hie/s3_fixture.py` starts an HFS for the HIE fixture on SQLite; leave its backend as it is.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Moving the image tag, removing `HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD`, any HFS time limit.
- Any SQL statement of Titration (ticket 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and the two integration test classes are green; `dotnet build` of `apphost` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
