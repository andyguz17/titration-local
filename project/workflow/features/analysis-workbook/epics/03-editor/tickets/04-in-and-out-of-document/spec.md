# Ticket 04 · Add to and Remove from document

Feature: `analysis-workbook` · Epic: `03-editor` · Size: S · Depends on: `03-editor/02-blocks-and-outputs`, `01-analyses-service/05-block-commands`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 4, "States" (Not in document)
- `docs/design/mockups/analysis/Workbook-Editor-State.dc.html` (the row mark and the band)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, Decision 5, section Contract (`SetBlockInDocument`)
- `apps/web/src/pages/analyses/`, `apps/web/src/stores/analyses.ts`, `apps/web/src/services/analyses/index.ts`
- `packages/ui/src/components/list-detail/list-detail.tsx` (`ListDetailBand`, `ListDetailBandAction`)

## Requirement

The first action of the selected block, saved at once:

- The action reads "Remove from document" when the block is in the Document and "Add to document" when it is not. Pressing it calls the store's `setBlockInDocument(blockId, value)`, which calls the service and replaces the open analysis with the answer; the button is busy (`aria-busy`) while the call runs and the edits in `draftCode` are untouched.
- Out of the Document: the row carries "Not in document" at its right edge (ticket 02 already draws it from `inDocument`) and the detail shows the band `ListDetailBand` "Not in document" with the action "Add to document" inside it, as drawn; the band sits above the body.
- A failed call keeps the state, shows the service message as the page's notice (the same part as the library's error notice) and lets the person retry by pressing again.

## Acceptance

1. Given block 3 (in the Document), when Remove from document is pressed, then row 3 shows "Not in document" at its right edge, the detail shows the band with Add to document, the action in the actions row reads "Add to document", and a reload keeps it.
2. Given that, when Add to document is pressed (in the band or in the actions row), then the mark and the band disappear and the action reads "Remove from document"; a reload keeps it.
3. Given an unsaved edit on block 2, when block 3 is taken out of the Document, then block 2's "Unsaved changes" mark is still there.
4. Given the titration service stopped, when the action is pressed, then the state does not change, a notice with the message shows, and nothing crashes.

## Constraints

- Build only what `Workbook-Editor-State.dc.html` draws; the band is `ListDetailBand`.
- Texts exactly: "Add to document", "Remove from document", "Not in document".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any other block action (ticket 05); the Document view (epic 06).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: store test for `setBlockInDocument` replacing the analysis and keeping `draftCode`; page tests for the two labels, the band and the failure notice.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
