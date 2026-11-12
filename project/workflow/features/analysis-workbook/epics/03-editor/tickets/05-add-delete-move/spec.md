# Ticket 05 · Add a block after, delete, move up and down

Feature: `analysis-workbook` · Epic: `03-editor` · Size: M · Depends on: `03-editor/02-blocks-and-outputs`, `01-analyses-service/05-block-commands`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 4, "States" (Empty draft); `docs/design/05-pending.md` rows 16, 85, 86
- `docs/design/mockups/analysis/Workbook-Editor.dc.html` (the actions row), `Create-First.dc.html`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, Decision 5, section Contract (`AddBlock`, `DeleteBlock`, `MoveBlock`)
- `apps/web/src/pages/analyses/`, `apps/web/src/stores/analyses.ts`, `apps/web/src/services/analyses/index.ts`
- `packages/ui/src/components/dialog/alert-dialog.tsx`, `dropdown-menu/`

## Requirement

The remaining block actions of the detail, saved at once through the store, each replacing the open analysis with the service's answer and keeping `draftCode`:

- Add block after: the menu of ticket 02 (Commentary, Query, Compute, Chart, Measure); choosing one calls `addBlock(type, afterBlockId = selected)`; the new block is selected and the list renumbers; a query or compute arrives out of the Document (the service's rule) and shows the band; the code editor, if open, shows the new block's default code.
- Delete: opens the confirmation box of pending row 86 (`AlertDialog`): title "Delete block N?", text "“<title>” and its result are removed from this analysis. This cannot be undone.", buttons Cancel and Delete (Delete is the destructive one); confirming calls `deleteBlock`; the selection moves to the block that took its number (or the previous one when the last was deleted); deleting the only block shows the Empty draft state: the list says "No blocks yet" with the five types as buttons to add the first block, and no block is selected.
- Move up and Move down: call `moveBlock`; the selected block stays selected at its new position; at the ends the button is disabled (no call).
- Busy state on the pressed control while the call runs; a failure keeps the state and shows the page notice.
- Unsaved edits of other blocks survive every command; an unsaved edit of a deleted block is dropped.

## Acceptance

1. Given block 1 selected, when Add block after → Commentary, then "Untitled commentary" is block 2, selected, with an empty prose area, and the old block 2 is now 3; a reload keeps it.
2. Given the new block selected, when Move down, then it is block 3 and still selected; Move up twice puts it at 1 and Move up is then disabled.
3. Given it selected, when Delete, then the confirmation shows "Delete block 1?" and the text with “Untitled commentary”; Cancel closes it with no change; Delete again and confirm removes it, the list is back to nine, and block 1 ("Why pending tests at discharge matter") is selected.
4. Given Add block after → Query on block 9, then block 10 is a query out of the Document with the band, meta "Not run yet" and the empty result area.
5. Given the draft "Weekend discharges" (one block), when its block is deleted, then the Empty draft state shows with the five types; choosing Compute adds block 1.
6. Given an unsaved edit on block 2, when a block is added after block 5, then the edit is still there.

## Constraints

- The confirmation is the only modal; its texts exactly as above (pending row 86).
- Texts: "Add block after", "Move up", "Move down", "Delete", "No blocks yet".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Drag to reorder; renaming a block; duplicating.
- Query this view (epic 05) and the Assistant's proposals.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: store tests for the three commands, the selection rules and `draftCode` handling; page tests for the menu, the confirmation texts, the disabled ends and the empty draft state.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
