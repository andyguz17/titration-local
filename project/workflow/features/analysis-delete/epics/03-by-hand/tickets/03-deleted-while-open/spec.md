# Ticket 03 · An open analysis that the Assistant deletes lands on the library

Feature: `analysis-delete` · Epic: `03-by-hand` · Size: S · Depends on: `03-by-hand/02-library-delete`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/brief.md` (Understanding; decision 8)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/stores/assistant.ts` (where a finished tool call of the Assistant makes the page read again: `rereadAfterWrite`), `apps/web/src/stores/analyses.ts` (`rereadAfterWrite`, `failedOpen`, `notFound`)
- `apps/web/src/pages/analyses/AnalysisScaffold.tsx` (the notice "This analysis does not exist."), `apps/web/src/shell/routeParams.ts` (`useGoToEntry`)
- Tests: `apps/web/src/pages/analyses/AnalysisPage.test.tsx`, `apps/web/src/stores/assistant.test.ts` if present, `apps/web/src/stores/analyses.test.ts`

## Requirement

A person has an analysis open and asks the Assistant to delete it. When the Assistant's tool `titration_delete_analysis` finishes without error for the analysis that is open, the web takes the person to the library (`/analyses`), with the library read again so the analysis is not listed. The Conversation stays open in the Assistant panel with its answer.

Everything else keeps today's behaviour: an analysis that no longer exists, opened from a link, a Conversation's origin or a reload, shows "This analysis does not exist." with the link back to Analyses.

## Acceptance

1. With an analysis open, a finished `titration_delete_analysis` call for that analysis moves the page to the library and the analysis is not in it (test whose name contains "deleted by the Assistant").
2. A finished `titration_delete_analysis` call for another analysis leaves the open page where it is (test).
3. A failed `titration_delete_analysis` call (the service refused) leaves the open page where it is (test).
4. Opening the address of a deleted analysis shows "This analysis does not exist." (existing test still passes).

## Constraints

- No new notice, toast or dialog: landing on the library is the whole effect.
- The tool name is exactly `titration_delete_analysis` (ticket `04-assistant/01-mcp-tools` creates it); the web recognises it the way it already recognises the Assistant's write tools, not through a new channel.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Telling other people who have the analysis open.
- Changes to the Assistant or the MCP server.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
