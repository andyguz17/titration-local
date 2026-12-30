# Ticket 01 · Name an analysis

Feature: `saved-analysis-origin-and-name` · Epic: `03-self-naming` · Size: M · Depends on: none

## Read first

- `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md` (the feature brief; Behaviour, States, Acceptance)
- `/home/andres/Helios/titration/.claude/workflow/features/saved-analysis-origin-and-name/brief.md`, "Decisions from the briefing"
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Domain/Analyses/Pages/PageAnalysis.cs`, `AnalysisOrigin.cs`
- `services/titration/Titration.Application/Analyses/Pages/IPageAnalysisWriter.cs`, `PageAnalysisDto.cs`
- `services/titration/Titration.Infrastructure/Analyses/Pages/NpgsqlPageAnalysisWriter.cs`, `StoredPageAnalysis.cs`, the migrations `036_page_analyses.sql` and `040_analysis_origin_version.sql`
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs`, `services/titration/openapi/titration.json`, `services/titration/README.md` (Analyses)
- `docs/decisions/0033-conversations-list-rename-delete.md` (the precedent: a title set by hand is never replaced by the title rule)
- `services/titration/Titration.Application/Analyses/UpdateAnalysis/UpdateAnalysisHandler.cs` (the rename of the earlier block analyses; its length rule, not its reader)

## Requirement

Use case `NameAnalysis`: a page analysis takes a new title, and remembers who set it.

- `PUT /analyses/{id}/title` with `{ "title": string, "setBy": "person" | "assistant" }`, scoped to the Organization of the request. The title is trimmed.
- 200 `{ id, title, titleSetBy }`. The same title again is 200.
- 400 `invalid_title`: empty after trimming, or longer than 120 characters.
- 404 `analysis-not-found`: no such page analysis in the Organization.
- 409 `title_set_by_person`: `setBy` is `assistant` and the title was last set by a person. The title stays.
- `GET /analyses/{id}` (page analysis) carries `titleSetBy`: `assistant` for an analysis as it is made, `person` once a person named it.
- The name works on a draft and on an analysis in the Library, and on any version; it makes no version and changes nothing else of the analysis, nor anything of a playbook.
- The Library list, and every read of the analysis, answer the new title at once.
- One log line `analysis.named` with the Organization id, the analysis id and who set it; never the title.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `PUT /analyses/{id}/title` with a person's title answers 200; `GET /analyses/{id}` then has that title and `titleSetBy` `person`; `GET` of the Library lists it under the new title.
2. A title of spaces only, or of 121 characters, is 400 `invalid_title` and the title stays.
3. An unknown id, or an id of another Organization, is 404 `analysis-not-found`.
4. After a person's title, `setBy` `assistant` is 409 `title_set_by_person` and the title stays; before any person's title, `setBy` `assistant` is 200.
5. The version number of the analysis is the same before and after.

## Constraints

- One handler per command (rule 11); the title has one column, no second name beside it.
- The contract is the OpenAPI file; regenerate the web's types.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, Library, playbook.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The sibling rule (`02-sibling-names`), the MCP tool (`03-assistant-names`), the web (`04-rename-by-hand`).
- The earlier block analyses and their `PUT /analyses/{id}`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; the OpenAPI file and the web's generated types are regenerated when the contract changed.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets; a log line never carries a title.
- Nothing committed; the report lists the files touched.
