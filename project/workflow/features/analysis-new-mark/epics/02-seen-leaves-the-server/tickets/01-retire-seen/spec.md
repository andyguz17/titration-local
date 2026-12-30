# Ticket 01 · Seen is retired from the server and the contract

Feature: `analysis-new-mark` · Epic: `02-seen-leaves-the-server` · Size: M · Depends on: `01-mark-and-count/03-latest-version-only`

## Read first

- `AGENTS.md` (rules 1, 2, 13, 20)
- `.agents/skills/backend/SKILL.md` (find every caller; change the contract and every consumer together; remove the old path)
- `docs/modules/02-analysis/analysis-new-mark/brief.md` ("Contracts and data")
- `docs/decisions/0042-page-check-on-the-server-and-pages-drawn-freely.md`, point 8 (what differs is not changed)
- `services/titration/Titration.Application/Analyses/MarkBlockSeen/`, `ApplicationServiceCollectionExtensions.cs`
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (the `.../differs/{fingerprint}/seen` route)
- `services/titration/Titration.Application/Analyses/Pages/PageAnalysisDto.cs`, `PageAnalysisVersionDto.cs`, `PageAnalysisVersionContent.cs`; `GetAnalysis/GetAnalysisHandler.cs`, `GetPageAnalysisVersion/GetPageAnalysisVersionHandler.cs`
- `services/titration/Titration.Infrastructure/Analyses/Pages/NpgsqlPageAnalysisWriter.cs`, `NpgsqlPageAnalysisReader.cs`; `Database/Migrations/049_page_analysis_block_fingerprints.sql` and how the folder numbers a new migration
- `services/titration/Titration.Tests/Analyses/PageAnalysisSeenTests.cs`, `PageAnalysisDiffersTests.cs`, `AnalysisReadAndCreateHandlerTests.cs`
- `services/titration/openapi/titration.json`, `apps/web/src/services/titration/openapi.gen.ts`, `services/mcp/` (the client generated from the contract), and the READMEs of the three workspaces for how each is regenerated

## Requirement

Titration no longer keeps or answers which differing blocks a person has seen.

## Acceptance

1. `PUT /analyses/{id}/versions/{number}/differs/{fingerprint}/seen` no longer exists (404 or 405).
2. `GET /analyses/{id}` and `GET /analyses/{id}/versions/{number}` still answer `differs` with the fingerprint, line and order of each block, and no `seen` field.
3. The table that kept Seen per person no longer exists after the migrations run.
4. `services/titration/openapi/titration.json` names neither the route nor the field, and the generated clients of the web and of the MCP service match it.
5. What differs between versions is worked out exactly as before.

## Constraints

- Remove the `MarkBlockSeen` use case, its registration, the endpoint, the reader and writer methods, the `Seen` field of the differing block DTO, and `PageAnalysisSeenTests.cs`; drop the table with a new migration (existing migrations are never edited). No data is moved: nothing stored survives a deploy.
- Regenerate the OpenAPI document and both clients with the repo's own commands; never edit generated files by hand.
- Update `services/titration/README.md` (page analyses, migration notes) and `services/mcp/README.md` in place where they mention Seen.
- The Assistant's knowledge files are not touched: the sentence that the page marks what differs by itself stays true.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Telling added blocks from changed ones.
- Anything in `apps/web` beyond the regenerated client and what it needs to compile.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that asserted what this ticket retires is changed or removed here (AGENTS.md rule 20), with no compatibility path left.
- `pnpm check`, `pnpm test` and `pnpm build` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that describes what was removed.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
