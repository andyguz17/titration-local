# Ticket 02 · Block head: the visible actions and the ⋯ menu

Feature: `analysis-ui-polish` · Epic: `02-block-head` · Size: M · Depends on: `02-block-head/01-stacked-detail-head`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 15)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md` (layers)
- `docs/design/modules/02-analysis/brief.md` walkthrough point 4 (as epic 01 leaves it); `docs/design/mockups/analysis/Workbook-Editor.dc.html`, `Workbook-Editor-Actions.dc.html`
- `apps/web/src/pages/analyses/BlockDetail.tsx` (`BlockActions`, `BlockDetail` head, `AskToAddButton`, `CodeToggleButton`, `RunBlockButton`), `DeleteBlockDialog.tsx`, `PendingButton.tsx`, `RowMenu.tsx` (the existing ⋯ pattern), `blocks.ts`, `ClinicalDraftReview.tsx` (`DraftFlag`)
- `packages/ui/src/components/dropdown-menu/dropdown-menu.tsx` and its stories (`BlockActionsMenu`)
- Tests: `AnalysisBlockCommands.test.tsx`, `AnalysisBlocks.test.tsx`, `AnalysisBlock.permissions.test.tsx`, `AnalysisCode.test.tsx`, `AnalysisRun.test.tsx`, `ReadOnlyEditor.test.tsx`, `AnalysisClinicalDraft.test.tsx`, `AnalysesPages.dark.test.tsx`
- `.claude/workflow/features/analysis-ui-polish/brief.md`, decision 1

## Requirement

The block detail head uses the stacked header of ticket 01 and the decided actions (use case: *edit a block* in the workbook brief's catalog):

- First row, left (`ListDetailHeaderMeta`): the `SectionLabel` "N · Kind", then " · Unsaved changes" in the warning colour when a draft exists, then the clinical draft flag when present. Right: `ListDetailActions` with, in this order and only those the person may use:
  1. The Document icon button: a ghost icon-sized button with a document icon from `@helios/ui/icons`, `aria-pressed` true when the block is in the Document, `aria-label` and `title` "Remove from document" when in, "Add to document" when out; same `toggleDocument` and busy state as today.
  2. "Ask to add" (unchanged).
  3. "Show code" / "Hide code" (unchanged).
  4. "Run block" (unchanged, including the disabled hint).
  5. The ⋯ menu: a ghost icon-sized trigger with the more-horizontal icon, `aria-label` "Block actions", opening a `DropdownMenu` aligned to the end with: "Add block after" as a submenu (or a labelled group) listing the five block types, "Move up" (disabled on the first block), "Move down" (disabled on the last), a separator, "Delete block" in the destructive style that opens today's delete confirmation. Items the person may not use are absent; when none is allowed the ⋯ is absent.
- Second row: the title at full width.
- Read-only (`Open read-only`, a version): only "Show code" / "Hide code", no ⋯, as today.
- Busy states stay on the buttons that act (adding, moving, toggling), as today.
- Copy: "Delete block" in the menu (the dialog keeps its texts); `blocks.ts` holds any new label.
- Tests: the existing ones updated to the new placement (open the ⋯ menu before Move up, Move down, Delete, Add block after), plus `block head shows the kind, the status and the badge before the title` and `the block actions menu lists Add block after, Move up, Move down and Delete block`.

## Acceptance

1. In the Editor with a Commentary block that has a draft and a clinical draft, the head's first row contains the kind, "Unsaved changes" and the draft badge, and the actions row contains exactly the Document icon button, "Ask to add", "Show code" and "Block actions" (Show code stays, see Constraints); the title is in the row below.
2. On a Query block the actions row contains the Document icon button, "Ask to add", "Show code", "Run block" and "Block actions", in that order; no "Move up", "Move down", "Delete" or "Add block after" button is visible until "Block actions" is pressed.
3. Pressing "Block actions" opens a menu with "Add block after", "Move up", "Move down" and "Delete block"; "Move down" reorders the block and the list; "Delete block" opens the existing confirmation; Escape closes the menu.
4. The Document icon button toggles the block in and out of the Document; `aria-pressed` follows.
5. Read-only shows only "Show code".
6. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.

## Constraints

- No hand-rolled buttons or menus: `Button`, `DropdownMenu*` from `@helios/ui`.
- Vocabulary: "Remove from document", "Add to document", "Ask to add", "Run block", "Delete block"; never "chat".
- Do not touch scroll containers or `Block`/`ListDetail` heights: feature `frame-scroll` owns them.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Orchestrator decision (2026-11-05): a Commentary block keeps "Show code" / "Hide code", because today its text is edited only through that editor and no issue asks to remove the edit; the artboard draws the commentary head without Code (decision 1 of the brief assumed commentary has no code). Raise pending row 162 in `docs/design/05-pending.md` (raised `2026-11-05, analysis-ui-polish`, belongs to Analysis, status open): the Commentary head still shows Show code until an in-place text editor is drawn; then the drawn head (icon · Ask to add · ⋯) can be built. Acceptance 1 therefore reads: exactly the Document icon button, "Ask to add", "Show code" and "Block actions".

## Out of scope

- The "✦ n" conversations pill the design draws: not built.
- A responsive overflow by width.
- The delete confirmation's look (pending row 96).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
