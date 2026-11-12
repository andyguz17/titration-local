# Ticket 01 · The delete rules in one place and the preview of a deletion

Feature: `analysis-delete` · Epic: `02-service` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/brief.md` ("Decisions from the briefing" and the technical decisions under it)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md` (Run and test, Contract, Layout)
- `services/titration/Titration.Application/Analyses/`: `AnalysisGuard.cs`, `AnalysisSummaryDto.cs`, `AnalysisDto.cs`, `AnalysisPresenter.cs`, `IAnalysisReader.cs`, `DeprecateAnalysis/`, `ListAnalysesInFolder/`
- `services/titration/Titration.Domain/Analyses/Analysis.cs`, `AnalysisLifecycle.cs`
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (the `/deprecate` and `/publish-checks` routes as models)
- `services/titration/Titration.Infrastructure/Analyses/NpgsqlAnalysisReader.cs`; migrations 004, 008, 012, 014 under `Titration.Infrastructure/Database/Migrations/` (what is stored under an analysis)
- `services/titration/Titration.Tests/Analyses/`: `DeprecateAnalysisTests.cs`, `InMemoryLibrary.cs`, `AnalysesOpenApiTests.cs`

## Requirement

The service knows when an analysis can be deleted and says it wherever it describes an analysis, and a query named `PreviewDeleteAnalysis` says what a deletion would remove. Nothing is deleted in this ticket.

Rules, decided in one place of the Domain or Application layer and used by this ticket and the next:

- Published: not deletable, reason `published`.
- Draft or Deprecated: deletable.
- A run of the analysis is queued or running: not deletable right now, reason `run_in_progress`. This reason appears only in the preview and in the refusal of ticket 02, never in `deleteBlocked`.

Contract:

- `AnalysisSummaryDto` and `AnalysisDto` gain `deleteBlocked`: `null` when the analysis can be deleted, otherwise the string `"published"`. It is a string so a later reason is one more value.
- `GET /analyses/{id}/delete-preview`, operation id `PreviewDeleteAnalysis`, 200 with `{ "title", "owner", "allowed", "reason", "versions", "runs", "documents" }`: `allowed` is a boolean; `reason` is `null`, `"published"` or `"run_in_progress"` (published wins when both hold); `versions`, `runs` and `documents` are the numbers of saved versions, of runs of any status, and of documents linked to the analysis. 404 `analysis-not-found` for an unknown id or another Organization's analysis.

## Acceptance

1. `GET /analyses/{id}` of a new draft answers `"deleteBlocked":null`; of the published sample `tests-pending-at-discharge` answers `"deleteBlocked":"published"`. The items of `GET /analyses?folder=…` carry the same field.
2. `GET /analyses/{id}/delete-preview` of a new draft answers 200 with `allowed` true, `reason` null, `runs` 0 and `documents` 0, and the draft's title.
3. The same request for `tests-pending-at-discharge` answers `allowed` false, `reason` "published", and `versions` of 1 or more.
4. An unknown id, and a known id under another Organization, answer 404 with code `analysis-not-found`.
5. With a queued or running run, the preview of a draft answers `allowed` false and `reason` "run_in_progress" (covered by tests with the in-memory fakes).
6. The OpenAPI document lists the operation `PreviewDeleteAnalysis` and the `deleteBlocked` property.

## Constraints

- One handler per query, named `PreviewDeleteAnalysis`, in its own folder under `Titration.Application/Analyses/`; handlers do not call each other; every read is scoped to the Organization.
- No migration: the counts are read from the existing tables.
- The existing contract of `AnalysisDto` and `AnalysisSummaryDto` only grows; no field is renamed or removed. Find every consumer and fake of those records across the repo (web types are generated; `services/mcp` generates its client from the OpenAPI document) and keep them compiling.
- No PHI and no analysis title in logs.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting anything (ticket 02).
- Any rule about the owner (issue #169).
- The web and the MCP tools.

## Definition of done

- xUnit tests for the rules, the handler and the endpoint (WebApplicationFactory with the in-memory fakes) pass, and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `pnpm --filter @titration/web check` and `pnpm --filter @titration/mcp check` still pass against the new contract.
- `services/titration/README.md` lists the new operation in its Contract section.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and "Side effects checked".
