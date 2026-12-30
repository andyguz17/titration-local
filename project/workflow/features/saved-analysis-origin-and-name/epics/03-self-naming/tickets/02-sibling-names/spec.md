# Ticket 02 · Siblings never share a name

Feature: `saved-analysis-origin-and-name` · Epic: `03-self-naming` · Size: M · Depends on: `03-self-naming/01-name-an-analysis`

## Read first

- `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md` (the feature brief; Behaviour, States, Acceptance)
- `/home/andres/Helios/titration/.claude/workflow/features/saved-analysis-origin-and-name/brief.md`, "Decisions from the briefing"
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Domain/Analyses/Pages/PageAnalysis.cs`, `AnalysisOrigin.cs`
- `services/titration/Titration.Application/Analyses/Pages/IPageAnalysisWriter.cs`, `PageAnalysisDto.cs`
- `services/titration/Titration.Infrastructure/Analyses/Pages/NpgsqlPageAnalysisWriter.cs`, `StoredPageAnalysis.cs`, the migrations `036_page_analyses.sql` and `040_analysis_origin_version.sql`
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs`, `services/titration/openapi/titration.json`, `services/titration/README.md` (Analyses)
- `services/titration/Titration.Application/Analyses/CreatePageAnalysis/CreatePageAnalysisHandler.cs`, `SaveAnalysisToLibrary/SaveAnalysisToLibraryHandler.cs`, `SavedToLibrary.cs`
- `docs/decisions/0043-a-report-belongs-to-one-analysis-and-saved-work-comes-first.md` point 5

## Requirement

The rule: a page analysis whose origin is a playbook never takes, and is never saved under, a title that another analysis saved in the Library of the same Organization with the same playbook as origin already has. Titles are compared trimmed and without regard to case; the playbook is the stored origin name. An analysis with no playbook is outside the rule, and so is a sibling that is still a draft.

It is kept in three places, each answering 409 `title_taken` with a message a person can read and, in the body, `taken`: the titles the saved siblings have, in alphabetical order:

- `NameAnalysis` (`PUT /analyses/{id}/title`), for a person and for the Assistant, on a draft and on a saved analysis.
- `CreatePageAnalysis` (`POST /analyses/pages`) with a playbook origin.
- `SaveAnalysisToLibrary` (`PUT /analyses/{id}/library`): the analysis is not saved.

Two saves at once of two drafts of one playbook with one title save exactly one. An analysis keeps its own title: naming it with the title it has is 200.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With "A" saved from playbook P, naming a second analysis of P "a " (any case, spaces around) is 409 `title_taken`, `taken` holds "A", and its title stays.
2. Making an analysis from P with the title "A" is 409 `title_taken`; with another title it is 201.
3. A draft of P titled "B", when a sibling titled "B" is saved first, is refused at Save to Library with 409 `title_taken` and stays a draft; renamed, it saves.
4. Two saves at once of two drafts of P with the same title: one 201, one 409 `title_taken`.
5. An analysis with no playbook may take and be saved under the title "A"; an analysis of another playbook too; the same title in another Organization too.

## Constraints

- The rule lives in the backend, in one place the three commands share; the database refuses what a race lets through.
- `taken` carries titles only, of the same Organization.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, Library, playbook.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any rule among analyses with no playbook (pending row 336).
- What the web or the Assistant say (`03-assistant-names`, `04-rename-by-hand`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; the OpenAPI file and the web's generated types are regenerated when the contract changed.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets; a log line never carries a title.
- Nothing committed; the report lists the files touched.
