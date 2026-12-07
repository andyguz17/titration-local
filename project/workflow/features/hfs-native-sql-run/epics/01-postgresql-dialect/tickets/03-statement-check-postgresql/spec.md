# Ticket 03 · The SQL check is done by PostgreSQL

Feature: `hfs-native-sql-run` · Epic: `01-postgresql-dialect` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md`
- `docs/decisions/0031-code-service.md` (points 1, 6 and 7), `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (point 2: SQL is one read query)
- `services/titration/Titration.Application/Code/ISqlStatementCheck.cs`: the port. It prepares one statement, never runs it, against empty tables shaped like the views
- `services/titration/Titration.Infrastructure/CodeTools/SqliteStatementCheck.cs`: today's adapter (Microsoft.Data.Sqlite and a P/Invoke of `sqlite3_error_offset`); registered at `services/titration/Titration.Infrastructure/InfrastructureServiceCollectionExtensions.cs:304`
- Its users: `services/titration/Titration.Application/Code/DiagnoseCode/SqlDiagnosis.cs` (messages, where they point, the suggested replacement), `services/titration/Titration.Application/Analyses/WriteCalculation/SqlCalculationCheck.cs`
- `services/titration/Titration.Application/Code/SqlFaultSpan.cs`, `SqlSyntaxCheck.cs`, `SqlStatements.cs`, `SqlLexing.cs`
- Tests: `services/titration/Titration.Tests/Code/DiagnoseCodeEndpointTests.cs`, `FormatCodeEndpointTests.cs`, `ProcessCodeToolsTests.cs`
- `services/titration/README.md` line 381 ("sql: SQLite itself, in process")

## Requirement

The port `ISqlStatementCheck` keeps its meaning (prepare one statement, never run it, against empty tables shaped like the views) and its adapter becomes PostgreSQL: the statement is prepared by the PostgreSQL server Titration already uses, in a transaction that is always rolled back, against temporary tables that have the names, the columns and the column types of the Organization's views. The fault it answers is PostgreSQL's own message and the position PostgreSQL gives, as an index into the code the person wrote.

What must keep working, now with PostgreSQL's messages:

1. `DiagnoseCode` for SQL: a statement that prepares has no problem; one that does not has one problem with the engine's message, placed where the engine points, and with a `replacement` when a name was misspelled and a close view or column name exists.
2. `WriteCalculation` for SQL: a statement that does not prepare is refused with its problems and lines, and nothing is written.
3. Declared parameters written `:name` are accepted wherever a value can stand; the position of a fault still points into the original text.

SQLite leaves the service: the SQLite adapter, its package reference and its P/Invoke are removed when nothing else in `Titration.Infrastructure` uses them.

## Acceptance

1. A calculation `select code::text as c, count(*) filter (where status = 'final') as n from <view> group by 1` is accepted.
2. A calculation that names a column that does not exist is refused; its problem's message is PostgreSQL's (`column "..." does not exist`), its line is the line of the name, and it carries the right column as `replacement` when one is close.
3. A calculation that names a view that does not exist is refused with a message that ends in `does not exist`.
4. A calculation that uses a function PostgreSQL does not have (`ifnull`) is refused.
5. A calculation with a declared parameter used as `:from_day` is accepted.
6. `select pg_sleep(30)` as a calculation's code is answered in under 5 seconds: the statement is prepared, never run.
7. After the checks of this ticket, Titration's database holds no table left by a check.
8. The existing code-service tests pass with PostgreSQL's messages.

## Constraints

- The statement is never executed and nothing it names can be changed: prepare only, inside a transaction that is rolled back, under the deadline the code tools already have.
- A check must not see Titration's own tables by an unqualified name: only the views' stand-in tables are on the search path.
- One connection use per check, returned to the pool; the editor asks on every pause in typing (ADR 0031, point 6 keeps the catalog for 30 seconds).
- Column types of the stand-in tables come from the catalog's column types; a column whose type the catalog does not know is text.
- The message shown is the engine's, in English, as it is (ADR 0031, point 7). No translation layer.
- No protected health information can reach a log: the tables are empty and the code is not logged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- HFS's own rules for a statement (single-part names, the function allow-list, refused clauses): HFS reports them when the statement runs.
- The formatter (`sqlparse`), the editor's suggestions in `apps/web`, the highlighting dialect in `packages/ui` (already PostgreSQL).
- ADR and README texts (ticket 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
