# Ticket 02 · Python, reads, refresh and limits

Feature: `analysis-artifact` · Epic: `03-calculation-runs` · Size: M · Depends on: `03-calculation-runs/01-run-calculations`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`
- `docs/decisions/0029-analysis-blocks-as-limited-processes.md`
- `services/titration/Titration.Application/Analyses/Compute/` (`IAnalysisCompute`, `ComputeContract`), `Analyses/Runs/Execution/ComputeBlockExecutor.cs` and `ComputeInputs.cs`, `Titration.Infrastructure/Analyses/Runtime/README.md`
- `Titration.Application/Analyses/Runs/ReadOutputRowsHandler.cs` and its tests `Titration.Tests/Analyses/RowWindow*Tests.cs`

## Requirement

Use cases: **RequestCalculation** (extended), **ReadCalculationRows**.

- **Python.** A Python calculation runs through `IAnalysisCompute` as a limited process with the binding that exists: `ctx.read("name")` gives a table, of a view or of a calculation it declares in `reads`; `ctx.param("name")` gives the value of a parameter it declares; `output("result", table)` gives its result. A calculation returns exactly one table: no output, more than one, or one that is not a table fails with "A calculation returns one table". Its other failures use the wording that exists ("Code failed: …", "Limit exceeded", "Timed out after N s", "Python is not available").
- **Reads.** Before a calculation runs, each calculation it reads is requested with the same values for the parameters that one declares, and waited for; if one fails, the reader fails with "X could not be calculated", naming it.
- **Refresh.** `{ parameters, refresh: true }` runs the calculation again even when a result is stored; the new result replaces the stored one for later identical requests. While it runs, a read of the earlier request still returns the earlier result.
- **The cap.** An analysis has at most 4 requests running at once; more wait as `queued`. With 32 waiting, a new one answers 429 `too_many_requests` ("This analysis is asking for too much at once.").
- **Rows.** `GET /analyses/{id}/calculation-results/{resultId}/rows?offset=&limit=` returns a window of a result's rows, with the same bounds as the row windows of a run.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a Python calculation that returns one row with the count of a view's rows, when it is requested, then the result is `ok` with that row.
2. Given a Python calculation that reads the SQL calculation `totals` and returns its `n` doubled, when it is requested, then the result is `ok`, the value is double, and a request of `totals` with the same parameters exists and is `ok`.
3. Given the calculation it reads fails, then the reader is `failed` with "totals could not be calculated".
4. Given Python that raises an error, then the result is `failed` with a reason that starts with "Code failed" and no row; given Python that outputs a number instead of a table, then `failed` with "A calculation returns one table".
5. Given a stored result, when the same request is sent with `refresh` true, then a new request runs with another id and a later `finishedAt`, and an identical request without `refresh` afterwards returns the new one.
6. Given 40 requests with 40 different values sent at once for a slow calculation, then no more than 4 are `running` at any read, some answer 429 `too_many_requests`, and every accepted one ends `ok`.
7. Given a result of 500 rows, when `rows?offset=200&limit=50` is read, then 50 rows come back starting at the 201st; a limit above the bound answers 400.

## Constraints

- The limited process contract and its limits stay as they are (ADR 0029); the only change in the binding is that `ctx.param` accepts the parameters the calculation declares.
- A circle of reads cannot be stored (the write door refuses it), so the reads of a request always end; still, never follow a calculation twice in one request.
- The cap is per analysis and enforced by the service, whatever the page asks.
- Log ids and names only.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The app's side of refresh and of the cap (`06-page-controls`).
- Downloading a result as a file.
- Python reaching other Organizations (ADR 0029, reopened with playbooks).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
