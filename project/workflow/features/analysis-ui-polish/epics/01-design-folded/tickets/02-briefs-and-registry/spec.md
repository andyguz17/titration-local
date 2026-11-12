# Ticket 02 · Brief, pending rows and registry

Feature: `analysis-ui-polish` · Epic: `01-design-folded` · Size: S · Depends on: `01-design-folded/01-analysis-canvas-sources`

## Read first

- `AGENTS.md` (rules 1, 3, 4, 8, 9, 10, 13)
- `.agents/skills/refine-canvas/SKILL.md` (step 5), `.agents/skills/design-brief/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`: the Design line, walkthrough points 4, 13 and the Publish point, the Artboards table, the Decision log
- `docs/design/05-pending.md` rows 16 and 109 and the dated notes at its end; `docs/design/03-artifacts.md` row "Titration Analysis" and the dated notes at its end
- `.claude/workflow/features/analysis-ui-polish/brief.md`, decisions 1 to 5
- `docs/design/mockups/analysis/canvas.json` as ticket 01 left it (the board count and the new row title)

## Requirement

The repository records the decision of 2026-11-05 where AGENTS.md rules 3 and 10 say it lives:

- `docs/design/modules/02-analysis/brief.md`:
  - The Design line names the next version number (one above the version `03-artifacts.md` records when this ticket starts) and the new artboard count.
  - Walkthrough point 4 says the block head reads in two lines (kind, status and badges with the actions on the first, the title below), names the visible actions (in the Document as an icon, Ask to add, Code, Run block, ⋯) and what the ⋯ menu holds (Add block after with the five types, Move up, Move down, Delete block). Point 13 says Restore confirms in a box at the top of the detail with the head actions hidden while it is open. The Publish point says Deprecate confirms in the same box in its danger tone under the Publish line. A sentence in the Document point says charts draw at one CSS pixel per unit, labels at the size of the body text.
  - The Artboards table gains rows for `Workbook-Editor-Actions`, `History-Restore` and `Publish-Deprecate` with one line each, numbered after the last existing row.
  - The Decision log gains a row dated 2026-11-05, next brief version, bold title **Block head, confirmation boxes and chart scale** naming the canvas version, the `analysis-ui-polish` briefing, issues #41 #33 #35 #53 #34, the proposal canvas folded the same day, and the five decisions in one line each.
- `docs/design/05-pending.md`: row 16 status becomes `in progress (2026-11-05: Restore and Deprecate boxes drawn in Analysis v<N> by analysis-ui-polish; the block error state is still undrawn)`; row 109's clause about `History.dc.html` reading "Autosaved 1 min ago" is replaced by `(History.dc.html fixed 2026-11-05)`; a dated note at the end: `2026-11-05: analysis-ui-polish folds the block head, the Restore and Deprecate boxes and the chart scale into Analysis v<N> from the proposal canvas "Analysis · proposal 2026-11-05 · polish", deleted afterwards; row 16 moves to in progress.`
- `docs/design/03-artifacts.md`: the Analysis row's Status cell reads `Published v<N> (2026-11-05: block-detail heads in two lines with the decided actions, Workbook-Editor-Actions, History-Restore and Publish-Deprecate added in a new row, charts at one CSS pixel per unit, the Working copy row of History as row 109 reads)`; its contents cell says the new count of artboards; a dated note at the end names the proposal canvas and that it is deleted.

`<N>` is the version number chosen by the Design line. If `conversation-order-and-scroll` has already raised the version on `main`, this ticket takes the number after it; the texts never hard-code 26.

## Acceptance

1. `grep -c "Workbook-Editor-Actions\|History-Restore\|Publish-Deprecate" docs/design/modules/02-analysis/brief.md` prints 3 or more; the Design line and the registry's Analysis row name the same version and the same artboard count, and that count equals the number of boards in `docs/design/mockups/analysis/canvas.json`.
2. The Decision log has a row starting `| 2026-11-05 |` containing `Block head, confirmation boxes and chart scale`, `#41`, `#53` and `Ask to add`.
3. Row 16 of `05-pending.md` contains `in progress (2026-11-05` and `block error state`; row 109 contains `fixed 2026-11-05` and not `still reads "Autosaved`.
4. `03-artifacts.md` contains `Published v<N> (2026-11-05` for the Analysis row and a dated note containing `analysis-ui-polish`.
5. Every file is English, sentence case, with the vocabulary of AGENTS.md rule 9.

## Constraints

- Edit in place (rule 4): no copies, no version suffixes; the canvas keeps the current version only.
- Say "Save version", never "commit"; "Assistant", never "chat".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The generator and the artboards (ticket 01); publishing (the orchestrator).
- Other modules' briefs.

## Definition of done

- Acceptance 1–5 hold.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
