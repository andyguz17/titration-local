# Ticket 01 · List the Library

Feature: `library-page` · Epic: `02-library-list` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/library-page/brief.md` (decisions 1, 8, 9, 10)
- `docs/modules/11-library/library-page/brief.md`, `docs/decisions/` ADR 0015, 0035
- `services/titration/README.md`
- `services/titration/Titration.Application/Analyses/Pages/` (`PageAnalysisDto.cs`, `IPageAnalysisReader.cs`, `LibraryMarking.cs`, `ListConversationAnalyses/`), `Titration.Infrastructure/Analyses/Pages/NpgsqlPageAnalysisReader.cs`, `Titration.Api/Analyses/AnalysesEndpoints.cs`, `Titration.Application/Organizations/People.cs`
- `services/titration/Titration.Tests/Analyses/` (`LibraryHandlerTests.cs`, `InMemoryLibrary.cs`, `PageAnalysesPersistenceTests.cs`)
- How the artifact panel computes its data date: `apps/web/src/pages/conversation/useAnalysisDataLine.ts` (the rule to reproduce in the service)

## Requirement

Query `ListLibrary` and route `GET /library` in `services/titration`: everything the Organization saved to the Library.

- Rows: page analyses whose Library mark exists. Drafts, block analyses and reports are not rows.
- Order: `updatedAt` descending, then `id`.
- Query `kind`: `all` (default) or `analysis`; both answer the same rows today. Any other value: 400 with a stable code.
- Response 200:

```json
{
  "items": [
    { "id": "…", "kind": "analysis", "title": "…", "origin": { }, "version": 2, "dataAsOf": "2026-10-06T04:12:00Z", "owner": "Maya Okafor", "updatedAt": "…" }
  ],
  "counts": { "all": 1, "analyses": 1 },
  "nextCursor": null
}
```

- `origin`: the same shape `GET /analyses/{id}` answers for a page analysis (Assistant, or playbook with its name and version).
- `version`: the number of the newest version.
- `dataAsOf`: the oldest data date among the results of the newest version; `null` when it has none.
- `owner`: the analysis's stored owner as a person's name (the naming `MadeBy` already uses).
- `counts`: totals of the whole result, not of the page returned. A shape that takes a second kind later without a new route.
- Scoped to the Organization of the request. Logged: one structured line per query with organization, user, kind and the number of rows; never a title.
- The OpenAPI document and the web's generated client types are updated if the repo generates them (ADR 0015).

## Acceptance

1. A page analysis created, written and saved appears as an item with the fields above; `kind` is "analysis".
2. A page analysis that is written but not saved is not an item.
3. A request with another Organization's id never lists it (test).
4. `counts.all` equals `counts.analyses` and equals the number of saved page analyses of the Organization.
5. `kind=report` answers 400 with a code; a request without `X-Organization-Id` is refused as the other routes refuse it.
6. Saving a second analysis later puts it first.

## Constraints

- CQRS and the folder layout of the backend skill; name `ListLibrary`.
- No protected health information in logs, errors or fixtures.
- Do not change `GET /analyses` or any existing DTO consumer.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `q`, `cursor`, `limit` (ticket 02). Reports. The block-analysis folder list.

## Definition of done

- Tests for the new behaviour pass (handler with fakes, persistence, endpoint, Organization scoping) and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `test` (or the workspace's names in its README) are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
