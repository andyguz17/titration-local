# Ticket 01 · Library items tell the latest version's sentence and date

Feature: `assistant-question-box` · Epic: `02-saved-analysis-opens` · Size: S · Depends on: none

## Read first

- `docs/modules/02-analysis/assistant-opens-saved/brief.md`, sections "Which one fits" and "Contracts and data"
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md`, decision 1
- `AGENTS.md` (rules 1, 2, 3, 9, 13, 20, 21)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Analyses/Pages/LibraryListDto.cs` (`LibraryItemDto`), `Titration.Application/Analyses/ListLibrary/ListLibraryHandler.cs`, `Titration.Infrastructure/Analyses/Pages/NpgsqlLibraryReader.cs`
- `services/titration/Titration.Infrastructure/Database/Migrations/044_page_analysis_versions.sql` (where a version's sentence and `made_at` live)
- `services/titration/Titration.Api/Analyses/LibraryEndpoints.cs` (`GET /library`)
- `services/mcp/Titration/PageAnalysisVersionTools.cs` 104-119 (`titration_list_library`)
- `services/assistant/.agent/skills/product/tool-choice/SKILL.md` line 34

## Requirement

The Assistant must be able to tell saved analyses apart from one listing. Each analysis item of the Library list gains two facts about its latest version: the sentence that says what that version changed, and when that version was made. They come with `GET /library` and so with `titration_list_library`, whose description names them. The tool-choice skill names `titration_list_library` as the way to find saved analyses by title.

## Acceptance

1. `GET /library` answers, for every item of kind analysis, `latestChange` (the sentence of its newest version, null when that version has none) and `latestChangeAt` (when that version was made, UTC).
2. After a change makes a new version of a saved analysis, the same item answers the new version number, the new sentence and the new date.
3. Items of kind report answer both fields as null.
4. `titration_list_library` returns the two fields unchanged and its description says what they are.
5. `tool-choice/SKILL.md` lists `titration_list_library` under Library.

## Constraints

- Organization scope as the list has today; no new endpoint, no new tool.
- Every consumer of `LibraryItemDto` is found and kept green (web Library table, OpenAPI client, tests); the web shows nothing new.
- The instruction text says what the tool gives, never how to match a question to an analysis.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any ranking, search by meaning or "fits" endpoint.
- Changes to the Library page.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/mcp test` and `pnpm --filter @titration/web check` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
