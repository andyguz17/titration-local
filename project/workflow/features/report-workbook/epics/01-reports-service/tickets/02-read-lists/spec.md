# Ticket 02 · Templates, published analyses, runs and what a run offers

Feature: `report-workbook` · Epic: `01-reports-service` · Size: M · Depends on: `01-reports-service/01-persistence-and-template`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/` ADR 0005, 0011, 0014, 0015, 0019
- `services/titration/README.md`, `services/titration/Titration.Infrastructure/Analyses/README.md`
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs`, `Titration.Api/OpenApi/`
- `services/titration/Titration.Application/Analyses/Runs/` (`RunDto.cs`, `IRunReader.cs`), `Titration.Application/Analyses/OutputPayload.cs`, `Titration.Infrastructure/Analyses/Runs/NpgsqlRunReader.cs`
- `services/titration/Titration.Tests/Analyses/RunEndpointTests.cs`, `InMemoryRuns.cs`, `AnalysesOpenApiTests.cs`

## Requirement

Four queries of the feature brief's API contract, each with its handler in `Features`-style folders under `Titration.Application/Reports/` and its endpoint in `Titration.Api/Reports/`: List report templates (`GET /reports/templates`), List published analyses (`GET /reports/sources/analyses`), List runs of an analysis (`GET /reports/sources/analyses/{analysisId}/runs`: whole-analysis runs that finished ok, newest first) and List outputs of a run (`GET .../runs/{runId}/outputs`). The outputs answer is what a report can place: `numbers` are the scalar values of the run's summary outputs, one entry per value with `ref` = `<output>.<field>`, a title a person can read, and the value formatted as the analysis shows it; `tables` are the table outputs (`ref` = output name, title, row count); `figures` are the chart outputs. They read the stored run outputs; nothing is computed or run.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. `GET /reports/templates` answers 200 with `executive-briefing` (`availability` `ready`, four sections each with `title`, `intent`, `needs`) and three templates with `availability` `later`.
2. `GET /reports/sources/analyses` answers 200 and lists published analyses only; `tests-pending-at-discharge` is among them with its name, folder and version; a draft analysis is not.
3. `GET /reports/sources/analyses/tests-pending-at-discharge/runs` answers `{"runs":[]}` when the analysis has no finished run, and after a run finishes ok lists it with `id`, `ranAt`, `dataAsOf`, `trigger`, `version`; a run of one block and a failed run are not listed.
4. `GET /reports/sources/analyses/unknown/runs` answers 404 with code `analysis_not_found`.
5. `GET .../runs/{runId}/outputs` answers 200 with `numbers`, `tables` and `figures`; every number has `ref` of the form `<output>.<field>`, `title`, `value` and `output`; an unknown run answers 404 `run_not_found`.
6. A request without `X-Organization-Id` is answered as `/analyses` answers it, and another Organization sees none of it.
7. The four paths and their schemas are in `services/titration/openapi/titration.json`.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Handlers are named after the use cases above (ADR 0005) and never call each other.

## Out of scope

- Reading a single table cell as a number.
- Creating anything.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization, report and run ids; no protected health information, no secrets, no section text.
- Nothing committed; the report lists the files touched.
