# Ticket 01 · Diagnose code: syntax in three languages, with the light catalog of views

Feature: `code-editor-assist` · Epic: `06-problems-in-the-code` · Size: L · Depends on: `02-code-service-format/01-code-tools-environment`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/backend/SKILL.md` ("Before changing anything", "Shape of a service", ".NET")
- `docs/decisions/` the ADR "Code service" written by ticket `01-design-fold/01-code-service-adr`
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `services/titration/Titration.Application/Code/` (port and Format use case)
- `services/titration/Titration.Infrastructure/Hfs/` (`HfsViewCatalog.cs`, `HfsAnalysisDataSource.cs` `ListViews`, `HfsCalls.cs`) and `Titration.Application/Analyses/ListViews/ListViewsHandler.cs`, `ViewDto.cs` (the expensive list this ticket must not use)
- `services/titration/Titration.Application/Analyses/Runs/Execution/SqlBlockExecutor.cs`, `SqlTables.cs` (parameters, the `-- output:` line, one SELECT)
- `services/titration/Titration.Infrastructure/Titration.Infrastructure.csproj` (packages)
- `services/titration/Titration.Tests/Hfs/HfsAnalysisDataSourceTests.cs`
- `services/titration/README.md`

## Requirement

Add the use case "Diagnose code" and `POST /code/diagnose` (operation id `DiagnoseCode`). Request: `language` (`json`, `sql`, `python`), `code`, and optionally `analysisId` and `blockId`. Answer 200: `problems`, each with `kind` (`syntax` here), `message`, 1-based `line`, `column`, `endLine`, `endColumn`, and an optional `replacement`. This ticket delivers syntax. JSON: the reader's first error, its message without the position suffix, at the reader's position. Python: `ruff check` with no project configuration, target py314 and no lint rules beyond the always-on syntax errors; report the first syntax error only (later ones are a cascade) with Ruff's message and span. SQL: SQLite itself, in process through `Microsoft.Data.Sqlite` (new package reference): open an in-memory database, create one empty table per view of the Organization with its columns (untyped) from a light catalog, and prepare `EXPLAIN <code>` with the three parameters bound to null; never step it. The message is SQLite's text without its "SQLite Error N:" wrapper. The position comes from `sqlite3_error_offset` (direct import on the connection handle, minus the `EXPLAIN ` prefix, mapped from UTF-8 bytes to line and column, the span extended to the end of the token); when the offset is unavailable or negative, the span is the first occurrence in the code of the name the message quotes; failing that, the first line that is not a comment. Code with more than one statement reports one problem, "Only one statement runs", on the second statement, and nothing is prepared. "no such table" and "no such column" messages are reported with `kind` `resource` (ticket 02 adds their replacement). The light catalog is a new read on the HFS data source that returns view names and column names only (no counts, no "data as of", no sample), cached in memory per Organization for `CodeTools:CatalogCacheSeconds`; when HFS cannot be read, SQL diagnosis answers no problems and the response carries `catalog: "unavailable"` (otherwise `"available"`). Without `analysisId` the same rules apply (the catalog is the Organization's). Limits and errors as in Format: `unsupported_language`, `code_too_large`, `code_tools_unavailable`. One log line per call without the code. Document in the service README.

## Acceptance

1. JSON `{"a":}` answers 200 with one problem of kind `syntax` at line 1.
2. Python with `if len(x) == 0` and no colon answers exactly one problem whose message is Ruff's "Expected `:`, found newline" at that line; valid Python that uses `ctx` and `output` answers no problems.
3. SQL `selec * from encounters` answers one problem with the message `near "selec": syntax error` at line 1 column 1.
4. SQL that reads an existing view with existing columns and the three parameters, with a first line `-- output: x`, answers no problems.
5. SQL naming a column that no view has answers one problem `no such column: <name>` whose span covers that name.
6. SQL `select 1; select 2` answers one problem "Only one statement runs" on the second statement.
7. Two diagnose calls within 30 seconds make one catalog read to HFS (asserted in a test with a counting fake).
8. With HFS unreachable, SQL diagnosis answers 200 with no problems and `catalog` `unavailable`.

## Constraints

- Advisory only: no use case that runs or saves code consults this one.
- The SQL is prepared, never executed; a guard rejects more than one statement before anything reaches SQLite.
- The cache is the single exception recorded in the ADR; it holds names and columns only, per Organization.
- The direct import of `sqlite3_error_offset` is isolated in one adapter with the fallback covered by a test; Linux is the target.
- No PHI in logs; the code and view contents are never logged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Python names and chart references (ticket 02).
- Replacements (ticket 02).
- Any change to how a run reports failures.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/titration test`, or the workspace's own test script as its `package.json` names it).
- The service builds and its OpenAPI document regenerates; `pnpm --filter @titration/web check` is green when the contract changed.
- Structured logs with ids, no protected health information, no secrets; the code text is never logged.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
