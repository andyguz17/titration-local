# Ticket 02 · Leaving a report with unsaved changes asks first

Feature: `report-assistant` · Epic: `01-unsaved-changes` · Size: S · Depends on: `01-unsaved-changes/01-no-automatic-save`

## Read first

- `docs/modules/03-report/report-assistant/brief.md` (the feature brief; its decisions bind this ticket)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 15)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/03-report/brief.md` (v4): "States" (Unsaved changes)
- `docs/design/modules/02-analysis/brief.md` (unsaved changes and the question on leaving)
- `apps/web/src/pages/analyses/AnalysisScaffold.tsx`, `AnalysisHead.tsx`, `blocks.ts` (how Analysis guards leaving with unsaved changes)
- `apps/web/src/pages/reports/ReportScaffold.tsx`, `routes.tsx`, `apps/web/src/shell/router.tsx`

## Requirement

Leaving a report that has unsaved changes asks first, with the same guard Analysis uses for an analysis with unsaved changes: the same component, the same choices, the wording adapted only where it names the thing ("report"). Leaving means any navigation out of the report (the "Reports" link, the sidebar, the browser's back out of the report, a link to the analysis) and closing or reloading the tab. Moving inside the report (sections, Visual and Source, Editor and Document) never asks. Staying keeps everything; leaving discards the unsaved text.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given unsaved text, when the person presses "Reports" above the title, then a question about the unsaved changes appears with a choice to stay and a choice to leave; choosing to stay keeps the Editor and the text.
2. Given unsaved text, when the person chooses another module in the sidebar and chooses to leave, then that module opens; opening the report again shows the section "Empty".
3. Given unsaved text, when the person moves between Editor and Document or between sections, then no question appears.
4. Given no unsaved text, when the person leaves the report, then no question appears.
5. Given an analysis with unsaved changes, the question on leaving it works as before.

## Constraints

- If the Analysis guard lives inside `pages/analyses`, move it to a shared place used by both; do not write a second guard.
- No modal for content: the guard is the existing confirmation of Analysis.
- One standard with Analysis: reuse what Analysis already has (component, hook, tool shape, wording pattern); when it lives inside `pages/analyses`, move it to a shared place and keep Analysis working, never copy it.
- The Assistant gets nothing a person does not have: no endpoint, check or state that exists only for it.
- Vocabulary: Assistant, Conversation, Plan; never "chat". No protected health information, tool input, tool result or text in any log.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A save control (issue #210).
- Remembering unsaved text across a reload.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
