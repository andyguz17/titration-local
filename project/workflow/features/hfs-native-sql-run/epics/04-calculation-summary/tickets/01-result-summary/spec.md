# Ticket 01 · titration works the summary of a result out and answers it

Feature: `hfs-native-sql-run` · Epic: `04-calculation-summary` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md`
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (point 6: the Assistant reads a result through a tool, bounded in rows, and quotes only what it read there), `docs/decisions/0014-titration-service.md` point 7
- `services/titration/Titration.Application/Analyses/Calculations/`: `CalculationResultDto.cs` (columns with name and type, the first row window, `CalculationRowsDto`), `CalculationLimits.cs`, `Execution/CalculationExecutor.cs`
- `services/titration/Titration.Application/Analyses/Runs/Execution/SqlTables.cs:38-52` (how a result's column is typed Number or Text) and `services/titration/Titration.Domain/Analyses/Block.cs:16` (`ColumnType`)
- Storage: `services/titration/Titration.Infrastructure/Database/Migrations/037_calculation_requests.sql` and `038_*.sql` (jsonb `columns` and `rows`, `row_count`, `truncated`), `StoredCalculationResult.cs`, `NpgsqlCalculationQueue.cs`, `NpgsqlCalculationRequests.cs`
- Handlers `ReadCalculationResults/` and `ReadCalculationRows/`; endpoints `GET /analyses/{id}/calculation-results` and `.../{resultId}/rows` (`services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs:188,194`)
- `services/titration/openapi/titration.json` and the generated clients of `services/mcp` and `apps/web`
- Tests: `services/titration/Titration.Tests/Analyses/CalculationRequestsPersistenceTests.cs`, `PageCalculationsPersistenceTests.cs`
- `services/titration/README.md`, "Contract" (lines 407-421)

## Requirement

Every finished calculation result, of a SQL or a Python calculation, carries a summary of each of its columns, worked out over all the rows that are stored (not over a window), once, when the result is stored, and kept with it. Reading the result answers it.

Per column, in the order of the result's columns:

| Field | For | Content |
|---|---|---|
| `name`, `type` | every column | As in the result's columns. |
| `empty` | every column | How many rows hold no value (null, or an empty text). |
| `distinct` | every column | How many different values the other rows hold. |
| `min`, `max` | number columns | The lowest and the highest value. |
| `mean` | number columns | The mean of the values that are not empty. |
| `from`, `to` | text columns whose every value that is not empty is an ISO day or date-time | The earliest and the latest, as written. |
| `mostCommon` | text and boolean columns | Up to five `{ "value", "count" }`, most frequent first, ties in the order of the value. |

A result with no rows has a summary with every column, `empty` 0 and `distinct` 0, and no other field. A result that was cut at the row limit (`truncated`) is summarised over the rows that are stored; the existing `truncated` says so. A failed result has no summary.

`GET /analyses/{id}/calculation-results` answers `summary` (the list above) inside each finished result. The rows endpoint is unchanged.

## Acceptance

1. Given a result of 500 rows with a number column `i` from 0 to 499, its summary says `min` 0, `max` 499, `mean` 249.5, `distinct` 500, `empty` 0.
2. Given a text column that is `a` in 300 rows, `b` in 150 and empty in 50, its summary says `empty` 50, `distinct` 2 and `mostCommon` `a` 300 then `b` 150, and has no `min`, `max` or `mean`.
3. Given a text column of ISO days, its summary has `from` and `to`.
4. Given a result with no rows, every column has `empty` 0 and `distinct` 0.
5. Given a failed calculation, its result has no `summary`.
6. Asking again for a stored result answers the same summary without working it out again.
7. The OpenAPI document carries `summary`; the clients of `services/mcp` and `apps/web` are regenerated.

## Constraints

- The summary is worked out from the rows in memory, in the application layer, with no call to HFS and no SQL over the stored jsonb.
- It is stored with the result (a migration adds what the store needs). Nothing stored before is back-filled: everything stored is wiped on deploy; a stored result without a summary answers without the field.
- The values in `mostCommon`, `min`, `max`, `from` and `to` are values of the result's rows and stand under the same rules as the rows themselves (ADR 0035 point 6, ADR 0014 point 7); nothing of them is logged (rule 12).
- Optional fields are absent when they do not apply (no nulls), as the existing DTOs do.
- The page does not show the summary: no change in `apps/web` beyond the regenerated types.
- `services/titration/README.md` ("Contract") describes the field.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The tool of the Assistant (ticket 02).
- Outputs of analysis runs (blocks of a run), the data profile, the view profile.
- Paging or a larger row window for the Assistant.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `pnpm --filter @titration/web check` is green after the types are regenerated.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
