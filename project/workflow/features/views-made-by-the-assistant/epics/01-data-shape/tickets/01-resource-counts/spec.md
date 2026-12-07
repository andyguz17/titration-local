# Ticket 01 · Resource types and their counts

Feature: `views-made-by-the-assistant` · Epic: `01-data-shape` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `docs/decisions/0037-views-made-by-the-assistant.md` (the decision this feature builds)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`, sections "HFS" and "The views seam"
- `services/titration/Titration.Infrastructure/Hfs/HfsCalls.cs` and `HfsAnalysisDataSource.cs` (the only place that calls HFS)
- `services/titration/Titration.Application/Analyses/GetDataProfile/DataProfileKeeper.cs` (how a per-Organization answer is kept)
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (`GET /analyses/views/profile`)

## Requirement

Query `GetDataShape`: `GET /analyses/data/shape` answers which FHIR resource types of the Organization hold at least one resource in HFS and how many each holds. It is the first thing the Assistant reads when no view fits, and what tells "HFS holds data but no views" from "HFS is empty".

## Acceptance

1. Given HFS holds the sample, when `GET /analyses/data/shape` is asked with `X-Organization-Id`, then it answers 200 with `{ items: [{ resourceType, count }] }` ordered by `resourceType`, each `count` equal to the `total` HFS answers for `<resourceType>?_summary=count` with that Organization as tenant.
2. No item has `count` 0, and `ViewDefinition` and `Library` are never items (they are not the Organization's clinical data).
3. Given an Organization whose HFS holds no resource, then `{ items: [] }` with 200.
4. Without `X-Organization-Id` the answer is the one every `/analyses` route gives for a missing Organization.
5. When HFS cannot be reached the answer is the same failure `GET /analyses/views` gives in that case, never an empty list.
6. The answer is kept per Organization for `Analyses:DataProfileMinutes` and served from the kept one meanwhile; the OpenAPI document lists the operation `GetDataShape`.

## Constraints

- One handler for the query, named `GetDataShape`; HFS is reached only through the existing HFS adapter and the application port (ADR 0014 point 4).
- The resource types asked come from what HFS says it holds (its capability statement), not from a list typed in code.
- HFS is asked at most `Analyses:ViewCountsAtATime` types at a time.
- The Organization comes from the request context, never from a header read in the handler.
- Logs carry the Organization id, how many types hold data and the duration; never a count per type at Information level, never a resource.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Element or value information (ticket 02).
- An MCP tool (ticket 03).
- Any change to the data profile or to how views are listed.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization id and the ids of the flow; no protected health information, no value read from a resource, no secrets.
- Nothing committed; the report lists the files touched.
