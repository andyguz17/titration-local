# Ticket 01 · The resources a block can reach

Feature: `code-editor-assist` · Epic: `07-suggestions` · Size: M · Depends on: `06-problems-in-the-code/02-diagnose-resources`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/backend/SKILL.md` ("Before changing anything", "Shape of a service", ".NET")
- `docs/decisions/` the ADR "Code service" written by ticket `01-design-fold/01-code-service-adr`
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `services/titration/Titration.Application/Code/` (the light catalog and the earlier-outputs reader of epic 06)
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs`
- `services/titration/Titration.Application/Analyses/ViewDto.cs`, `AnalysisDto.cs` (`ColumnDto`, `ColumnType`)
- `services/titration/README.md`

## Requirement

Add the query "Get code resources" and `GET /analyses/{id}/blocks/{blockId}/code-resources` (operation id `GetBlockCodeResources`). It answers what the code of that block can reach, from the same sources problems use, so that suggestions and problems never disagree: `views` (each `name` and `columns` with `name` and `type`; the type is the view's column type when the catalog knows it, otherwise absent), `viewsAvailable` (false when the FHIR server could not be read, with `views` empty), and `outputs` (for each output of the latest ok result of every earlier block: `name`, `kind` (`table`, `measures`, `chart`, `value`), `blockPosition`, and `columns` for tables). An unknown analysis or block answers the service's not-found. The light catalog gains column types if it does not carry them yet; it stays without counts. Document in the README.

## Acceptance

1. For a block of an analysis that has run, the answer lists every view the Organization holds with its columns, and the outputs of earlier blocks only (none of the block itself or later blocks).
2. A table output carries its columns; a measures output carries none.
3. For the first block of an analysis, `outputs` is empty.
4. With the FHIR server unreachable the answer is 200 with `viewsAvailable` false, `views` empty and `outputs` filled.
5. The call makes no row count and no "data as of" request to the FHIR server (asserted with a counting fake).
6. The OpenAPI document lists `GetBlockCodeResources`.

## Constraints

- Same sources and rules as Diagnose (one reader for earlier outputs, one catalog).
- Organization scoping; no permission keys exist yet (pending row 97), so every view of the Organization is listed.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Saved SQL queries (not referenceable from a block, Explore brief).
- Suggestions for Transforms or CDS Hooks.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/titration test`, or the workspace's own test script as its `package.json` names it).
- The service builds and its OpenAPI document regenerates; `pnpm --filter @titration/web check` is green when the contract changed.
- Structured logs with ids, no protected health information, no secrets; the code text is never logged.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
