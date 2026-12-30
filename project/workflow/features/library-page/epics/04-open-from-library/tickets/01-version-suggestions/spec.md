# Ticket 01 · The suggestions of the newest version

Feature: `library-page` · Epic: `04-open-from-library` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/library-page/brief.md` (decisions 2, 3)
- titration: `services/titration/Titration.Infrastructure/Database/Migrations/044_page_analysis_versions.sql` (`made_in_turn`), `Titration.Domain/Analyses/Pages/PageAnalysisVersion.cs`, `Titration.Application/Analyses/Pages/PageAnalysisDto.cs`, `Titration.Api/Analyses/TurnIdHeader.cs`, `GetAnalysis`
- assistant: `services/assistant/README.md`, `migrations/0025_turn_suggestions.sql`, `src/conversation/turn.ts`, `src/conversation/infrastructure/postgres-conversation-store.ts`, `src/conversation/get-conversation/`

## Requirement

Two small reads, so the web can show the suggestions that were made when an analysis last changed, without calling a model.

1. titration: the page analysis answered by `GET /analyses/{id}` carries `madeInTurn`: the id of the turn that made its newest version, or `null` when that version was not made in a turn. Every consumer of the DTO keeps working; the OpenAPI document and generated types are updated if the repo generates them.
2. assistant: query `GetTurnSuggestions`, route `GET /turns/{turnId}/suggestions`, headers as the conversation routes. 200 `{"suggestions":["…"]}` with the turn's stored suggestions in order (an empty list when it has none). 404 with a stable code when no turn of the request's Organization has that id. It reads the store only; it never calls a model and never writes. Logged with organization, user and turn id.

## Acceptance

1. An analysis written with the header `X-Turn-Id: t-1` answers `madeInTurn` "t-1"; written with no turn id, `null`; after a later write in turn "t-2", "t-2".
2. `GET /turns/<id of an answered turn>/suggestions` answers the same list `GET /conversations/{id}` shows in that turn's `suggestions`.
3. An unknown turn id answers 404 with a code; a turn of another Organization answers 404.
4. No model call is made by either read (test: the harness is not invoked).

## Constraints

- No change to how suggestions are produced or stored. No new table.
- No protected health information in logs.
- Follow the existing structure of each workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Writing suggestions when a turn left none (pending row 287). Any web change.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass in both workspaces.
- The check and test commands of `services/titration` and `services/assistant` (their READMEs) are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
