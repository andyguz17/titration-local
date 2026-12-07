# Ticket 01 · Changing the open analysis in place

Feature: `analysis-artifact` · Epic: `07-change-by-asking` · Size: M · Depends on: `05-panel/03-render-check`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md` ("Conversation pages", "Client tools", "Stores", "Titration types")
- `docs/design/modules/02-analysis/brief.md` (walkthrough 3, "What is new after a change is marked on the page")
- `docs/design/mockups/conversation-first/project/Artifact-Updating.dc.html`
- `services/assistant/.agent/skills/` (the skill `analysis-page`) and how the page of the web is given to the Assistant as context (`apps/web/src/shell/currentPage.ts`, `pages/conversation/ConversationComposer.tsx`)
- `apps/web/src/artifact-frame/` (`newCalculations` in `load`) and `packages/ui/src/page/` (`isNew` on a result)

## Requirement

Use case: **ChangeAnalysisByAsking**.

- **Which analysis.** A message sent while an analysis is open names it as the item of the page. The skill `analysis-page` gains: a request that reads as a change of the open analysis changes that analysis (its calculations and its page) and never makes a second one; a new question makes a new analysis.
- **In place.** The panel stays open on the same analysis while the Assistant works, the header shows "Updating", and each new revision replaces the page without closing the panel or losing the view (Visual or Source).
- **New.** When the turn ends, the calculations that the turn created or rewrote are the new ones: the app compares the analysis before the turn's first write with the analysis after, and passes their names to the frame, so every kit part that reads one of them carries "New". The mark stays until the next turn that changes the analysis or until the analysis is closed.
- **The row.** The new answer ends with the row of the same analysis.
- A part the Assistant wrote without the kit carries no mark.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given an analysis made by the Assistant and open, when the person asks to add a part, then the header shows "Updating" while the Assistant works and the panel stays open.
2. When it finishes, the analysis' id is the same, its revision is higher, the conversation still has exactly one analysis, and the page shows a part it had before and a part with "New".
3. Given the person had Source selected when asking, then Source is still selected when it finishes.
4. Given Close and a click on the row, then no part carries "New".
5. Given a second change is asked, then only what that change added or rewrote carries "New".

## Constraints

- The comparison is of calculations (name and revision) between two reads of the analysis; nothing is stored for it.
- Never script the wording of the Assistant's answer; the skill states the principle.
- The mark is the kit's `New`; the app passes names only.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A mark on a part with no calculation behind it, or on prose.
- Undo of a change, History and Restore (`analysis-versions`).
- How long the mark stays beyond this rule (pending row 259).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
