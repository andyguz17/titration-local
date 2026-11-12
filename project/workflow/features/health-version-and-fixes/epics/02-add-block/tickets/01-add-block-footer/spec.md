# Ticket 01 · "Add block" at the foot of the Blocks list

Feature: `health-version-and-fixes` · Epic: `02-add-block` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 15)
- `.agents/skills/ui/SKILL.md` (list and detail, no modals, no hand-rolled markup, components from `@helios/ui`)
- `docs/design/modules/02-analysis/brief.md`, point 4 (Editor) and artboard `docs/design/mockups/analysis/Workbook-Editor.dc.html` (the `an-edadd` foot of the list)
- `apps/web/src/pages/analyses/BlockList.tsx` (`BlockRows`, `NoBlocks`), `apps/web/src/pages/analyses/BlockActionsMenu.tsx` (the "Add block after" submenu and how it calls `addBlock(type, block.id)`), `apps/web/src/pages/analyses/blocks.ts` (`BLOCK_TYPES`, `BLOCK_TYPE_LABELS`)
- `apps/web/src/pages/analyses/AnalysisFrame.tsx` (where the list is composed), `apps/web/src/stores/analyses.ts` (`addBlock(type, afterBlockId, viewId?)`, `blockBusy`)
- Tests: `apps/web/src/pages/analyses/AnalysisBlockCommands.test.tsx`, `apps/web/src/pages/analyses/AnalysisBlocks.test.tsx`

## Requirement

When an analysis has one or more blocks and they can be changed, the Blocks list ends with a secondary button "Add block" (plus icon, as the artboard draws it). Pressing it opens a dropdown menu with the five block types in the order and with the labels of `BLOCK_TYPE_LABELS` (Commentary, Query, Compute, Chart, Measure). Choosing one calls the existing use case `addBlock(type, <id of the last block>)`: the new block is appended last and selected, exactly as "Add block after" on the last block does. While a block is being added the button is busy (`aria-busy`) and does not fire twice. The button is absent when the analysis is read-only (a saved version is viewed, or the analysis is deprecated) or when the person lacks `blocks.add`. The empty state ("No blocks yet" with the five types) is unchanged.

## Acceptance

1. Given an analysis with 3 blocks, when the list renders, then the last element of the Blocks list is a button named "Add block".
2. Given that button, when pressed, then a menu lists exactly Commentary, Query, Compute, Chart, Measure; choosing "Chart" calls `addBlock("chart", "<id of block 3>")` and the menu closes.
3. Given the same analysis viewed as a saved version (read-only) or deprecated, or a session without `blocks.add`, when the list renders, then there is no "Add block" button.
4. Given an analysis with no blocks, when the list renders, then the empty state is as today and there is no second "Add block" button.
5. Unit tests named exactly `adds a block after the last one from the foot of the list` and `hides Add block when the blocks are read-only` exist in `apps/web/src/pages/analyses/AnalysisBlockCommands.test.tsx` and pass.

## Constraints

- Use `Button`, `DropdownMenu*` from `@helios/ui`, the same pieces as `BlockActionsMenu`; no popover with content, no modal.
- The foot of the list holds only "Add block" (briefing decision 4): no "Ask to add" there.
- Copy: "Add block" (not "New block", not "Create"). Vocabulary of rule 9.
- No new store action, no new endpoint: the existing `addBlock` with the last block's id.
- Keep the list's scroll behaviour: the button is part of the scrolling list foot, not a fixed bar.

## Out of scope

- Inserting between rows.
- Changing the `NoBlocks` empty state or the block head.
- Mockups and briefs (ticket 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
