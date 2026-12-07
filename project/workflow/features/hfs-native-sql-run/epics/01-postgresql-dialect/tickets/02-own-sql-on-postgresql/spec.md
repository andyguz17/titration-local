# Ticket 02 · The statements Titration writes for HFS work on PostgreSQL

Feature: `hfs-native-sql-run` · Epic: `01-postgresql-dialect` · Size: M · Depends on: `01-postgresql-dialect/01-hfs-on-postgresql-everywhere`

## Read first

- `AGENTS.md` (rules 1, 2, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md`
- `gh pr view 2958 --repo HeliosSoftware/hfs` (sections "Change" and "Breaking changes")
- `services/titration/Titration.Application/Analyses/GetDataProfile/DataProfiler.cs:125-146` (`ProfileSqlOf`: `col <> ''`, `nullif(col, '')`, `like` and `substr` on dated columns)
- `services/titration/Titration.Application/Analyses/GetViewProfile/GetViewProfileHandler.cs:58,72`, `services/titration/Titration.Application/Analyses/Data/ProfileSql.cs`
- `services/titration/Titration.Infrastructure/Hfs/HfsAnalysisDataSource.cs:80,95,215`
- `services/titration/Titration.Application/Analyses/CreateView/CreateViewHandler.cs:115,143`, `services/titration/Titration.Application/Analyses/Runs/Execution/ComputeInputs.cs:96`
- `services/titration/Titration.Tests/Analyses/DataProfileTests.cs:105,513` (answers the profile SQL from an in-memory SQLite), `services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs`

## Requirement

With the HFS that contains hfs#2958 on PostgreSQL, the SQL of a `$sql-run` runs as PostgreSQL: columns are typed (boolean, integer, decimal, text), a boolean or a number cannot be compared with `''`, rows have no order without `ORDER BY`, and mixed-case names need double quotes. Every statement Titration itself writes and sends to HFS must give the same answers there as today:

1. **Data profile** (`ProfileSqlOf`): rows, filled count and distinct count per column, and the first and last full day of date and date-time columns, for columns of any type. A column that holds an empty text still counts as not filled.
2. **View profile** (`GetViewProfileHandler`): the same care for its count, group by and order by.
3. **Sample rows, count, column names, the test read of a new view, the inputs of a Python block**: checked and corrected where they rely on SQLite's loose typing or on an order no `ORDER BY` states.

Until the pin moves (ticket `05-release-pin-and-measure/01-pin-hfs-release`) the repository still runs HFS 0.2.10, whose engine for this SQL is SQLite: write each statement with constructs both engines accept (for example `cast(x as text)`, not `x::text`), so the suites stay green on 0.2.10 and the statements work on the new HFS.

## Acceptance

Observed on the stack, which runs the HFS that contains hfs#2958 on PostgreSQL.

1. Given a view with a text, a boolean, a decimal, a date and a date-time column, when the data profile is read, then the view is listed with no `problem` and every column carries `filledPercent` and `distinct`.
2. Given the flag that profiles date ranges is on in the stack, the date and date-time columns of that view carry `from` and `to` as `yyyy-MM-dd`; when the flag is off the step is skipped.
3. Given that view, its sample rows, its facts and its view profile answer 200 with rows and columns.
4. A test against a real HFS on PostgreSQL covers the profile statement over typed columns; the existing profile tests still pass.

## Constraints

- No dialect switch and no second copy of a statement: one statement, valid on both engines, until the pin moves.
- The numbers a profile answers must not change for data that is not an edge case of typing (the existing tests guard them).
- Column and view names stay quoted through `ProfileSql.Quoted`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The SQL people and the Assistant write (blocks, calculations, `hfs_run_sql`): passed through as written.
- The attachment's content type in `SqlRunRequest` (ticket 05/01).
- The statement check (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
