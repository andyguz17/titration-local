# Ticket 02 · Delete an analysis and everything stored under it

Feature: `analysis-delete` · Epic: `02-service` · Size: L · Depends on: `02-service/01-delete-rules-and-preview`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/brief.md` ("Decisions from the briefing" 1, 2, 3, 5 and the technical decisions)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Analyses/`: `DeleteBlock/`, `DeprecateAnalysis/`, `AnalysisGuard.cs`, `IAnalysisWriter.cs`, and the rules and preview added by ticket 01
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (routes `DeleteBlock` and `DeprecateAnalysis`), `Titration.Api/Errors/`
- `services/titration/Titration.Infrastructure/Analyses/NpgsqlAnalysisWriter.cs` (`LockAnalysis`, `DeleteBlock`, `Deprecate`), `Titration.Infrastructure/Analyses/Runs/NpgsqlRunProgress.cs`, the run worker and `VersionSummaryWorker`
- `services/titration/Titration.Infrastructure/Database/Migrations/`: 004, 008, 012 (cascades from `analyses`), 014 (`documents`, `on delete set null`), and `NorthgateAnalysesSample.cs` (a `DELETE FROM analyses` that relies on the cascades)
- The documents feature: `Titration.Api/Documents/DocumentsEndpoints.cs`, its Application folder and `FileSystemDocumentStorage`
- `services/titration/Titration.Tests/Analyses/`: `DeprecateAnalysisTests.cs`, `BlockCommandsEndpointTests.cs`, `InMemoryLibrary.cs`, `AnalysesOpenApiTests.cs`

## Requirement

A command named `DeleteAnalysis` removes an analysis for good, with everything stored under it, when the rules of ticket 01 allow it.

- `DELETE /analyses/{id}`, operation id `DeleteAnalysis`. No `Idempotency-Key` is required (as `DeleteBlock`); one that is sent is ignored.
- 204 with no body when deleted. Afterwards the analysis, its blocks and their stored results, its versions, its runs with their outputs, its schedule and its view reads no longer exist, and the documents linked to it are gone too: their records and their stored files.
- 404 `analysis-not-found` for an unknown id, another Organization's analysis, or one already deleted.
- 409 `analysis_published` with the message "Deprecate it first." for a published analysis.
- 409 `analysis_run_in_progress` with the message "A run is in progress. Try again when it finishes." when a run of the analysis is queued or running. Nothing is deleted.
- The check and the deletion happen under the analysis lock, in one transaction, so a run cannot start between them. A run that is asked for after the deletion finds no analysis (404, as today for an unknown id).
- One log line at Information when an analysis is deleted, with named properties: the analysis id, the person (`X-User-Id` as the service resolves it), the Organization id, and the numbers of versions, runs and documents removed. No title.

## Acceptance

1. `DELETE /analyses/{id}` of a draft answers 204; `GET /analyses/{id}` then answers 404 `analysis-not-found`, and the library list of its folder no longer has it.
2. Repeating the `DELETE` answers 404 `analysis-not-found`.
3. `DELETE /analyses/tests-pending-at-discharge` answers 409 with code `analysis_published` and message "Deprecate it first."; the analysis is still readable.
4. A deprecated analysis is deleted with 204 (tests).
5. With a queued or running run, `DELETE` answers 409 `analysis_run_in_progress` with its sentence and the analysis, its runs and its documents are intact (tests).
6. Deleting an analysis with versions, runs, a schedule and a linked document leaves no row of it in any table and no file of the document in the document storage (persistence tests on PostgreSQL and the storage).
7. A document that is linked to no analysis, and the documents of other analyses, are untouched (tests).
8. The log line is written once per deletion with the ids and counts (test, as `DeprecateAnalysisTests` does for its line).
9. The OpenAPI document lists `DeleteAnalysis` with 204, 404 and 409.

## Constraints

- One handler, `DeleteAnalysis`, in its own folder under `Titration.Application/Analyses/`; it reuses the rules of ticket 01 and does not call another handler.
- Every statement is scoped to the Organization. No soft delete, no "deleted" flag, no new table.
- A migration is allowed only if deleting the documents cannot be done correctly without one; say so in the report. Migrations are forward-only (ADR 0011).
- The file of a document is removed only after its record is gone for good; a failure to remove a file is logged at Warning with the document id and does not undo the deletion.
- Workers that write to a run of a deleted analysis must not crash or loop: find them (rule 2) and make a vanished analysis a quiet end, with a test.
- Error codes and sentences are exactly the ones above; the web and the Assistant show them verbatim.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The owner rule (issue #169), archiving, an activity log.
- Conversations of the Assistant about the analysis: they are not touched.
- The web and the MCP tools.

## Definition of done

- Handler tests with the in-memory fakes, endpoint tests with `WebApplicationFactory`, and persistence tests for the cascade and the documents pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `pnpm --filter @titration/mcp check` still passes.
- `services/titration/README.md`: the Contract section lists `DeleteAnalysis` (and `DeprecateAnalysis`, missing today), and a short paragraph says what deleting removes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and "Side effects checked".
