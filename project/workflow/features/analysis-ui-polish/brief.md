# Analysis UI polish

Slug: `analysis-ui-polish` · Created: 2026-11-05 · Branch: `feat/analysis-ui-polish` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`

## Request

`gh issues: 41, 33, 35, 53, 34`

- #41 (manual validation of analysis-assistant, PR #36): "Editor block head looks disorganized when a block carries badges." On a commentary block with "Unsaved changes" and "Clinical draft · changes requested", the kind and the status wrap beside the badge and the eight buttons (Remove from document, Add block after, Ask to add, Move up, Move down, Delete, Show code, Run block) wrap to a second row, squeezing the title. Expected: kind and status on one line with the badge, the title full width below, the actions in one row with an overflow menu.
- #33 (manual validation of analysis-versions, PR #32): "History list: the Working copy label overlaps the status text." The label "WORKING COPY" wraps to two lines and runs into "No unsaved changes". Expected: the version column fits the label so the status text starts after it, like the "0.1" rows.
- #35 (same validation): "Restore confirmation box is hard to read." The in-place `ConfirmBox` stretches across the detail column: title and sentence far left, Cancel and Restore far right. Expected: a compact box, text and buttons close together, the title set apart from the sentence. Deprecate on the Publish page uses the same component.
- #53 (manual validation of assistant-selection-ask, PR #52): "Document: the chart block is out of proportion with the page." On `/analyses/tests-pending-at-discharge/document` the chart "Weekly pending rate" renders much larger than the page: axis and point labels come out huge. Expected: the chart at the page's scale, labels in line with the body text. Same in the block detail of the Editor.
- #34 (same validation as #33): "Views line: the History count does not update after Save version until History is opened." Expected: the count updates as soon as the version is saved, from any view.

## Understanding

When this is done, the Editor's block head reads in two lines: kind, status and badges on the first with the actions in one row on the right, the title full width under them; five actions stay visible and the rest sit under a ⋯ menu. In History the Working copy row reads like the version rows, and pressing Restore opens a compact box under the head with the question, the consequence and the two buttons together; Deprecate on the Publish page opens the same box in its danger tone. Charts draw at the page's scale wherever the library draws them. The History count is right on arrival and reacts to a successful Save version, Restore or Deprecate without the page reloading. All of it was drawn with Andy on a proposal canvas first and lands on the official Analysis canvas and brief before the code (AGENTS.md rule 10).

## Scope

In:
- Analysis canvas: block-detail heads in two lines with the decided actions, three new artboards (the ⋯ menu open on a clinical draft with unsaved changes, Restore confirmed in History, Deprecate confirmed on Publish), charts at one CSS pixel per unit in the Editor and the Document, the Working copy row of `History.dc.html` reading as pending row 109 decides; brief walkthrough, artboards table and Decision log; `05-pending.md` rows 16 and 109; `03-artifacts.md`.
- `@helios/ui`: a stacked layout of the list-detail header (meta row with the actions, title below); `ConfirmBox` compact (max 520px, title 14/600, consequence 13 muted, buttons right-aligned inside); charts measured against their container so viewBox units are CSS pixels.
- `apps/web`: the block head uses the stacked header with the visible set in Document (icon button) · Ask to add · Show/Hide code · Run block · ⋯ and the menu Add block after (five types) · Move up · Move down · Delete block; the Working copy row gets its lead column; the Restore box at the top of the version detail with the head actions hidden while it is open; the Deprecate box 28px under the Publish line; the History count read on arrival like Runs and refreshed after Save version, Restore and Deprecate.

Out:
- The "✦ n" conversations pill the design draws in the block head: the product never built it (not asked by any issue); it stays drawn, not built.
- The delete-block confirmation (pending row 96) and the block error state (the rest of row 16): undrawn, unchanged.
- A responsive overflow that moves actions into ⋯ by width: the visible set is fixed (decision 1).
- Serving charts differently from the service: nothing changes in the stored `ChartSpec` or its rows.
- The scroll regions of the block detail: feature `frame-scroll` (analyzed 2026-11-05) owns them; this feature touches only the head's composition. If `frame-scroll` lands on `main` first, this branch is rebased on it before the pull request.
- The Analysis canvas version number: `conversation-order-and-scroll` (executing in another session) also publishes a new version; epic 01 takes the next number after the one `03-artifacts.md` records at execution time and rebases if that pull request lands first.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Block head: which actions stay visible, which go under ⋯? | Option A, confirmed on the proposal canvas (H1, H2): first line kind · status · badges left, actions right in one row; title full width below. Visible: in the Document (icon button, pressed when in), Ask to add, Show/Hide code, Run block, ⋯. Under ⋯: Add block after (five types), Move up, Move down, separator, Delete block in the danger colour. A Commentary block has no code and no Run block, so it shows the icon, Ask to add and ⋯. | Keeps the brief's "Remove from document first among the actions" and the drawn Code · Run block · ⋯; moving and deleting take two clicks, which Andy accepted. Option B (only Code, Run block, ⋯) and option C (responsive overflow) dropped. |
| 2 | Fold the proposal into the official Analysis canvas? | Yes, explicit ("Si mucho mejor", 2026-11-05) to the list: H1/H2 head, R1 Working copy row and Restore box, R2 Deprecate box 28px under the Publish line (first draft touched the line, corrected), D1 chart at the page's scale. | Rule 10: a delivery decision is drawn, folded and only then built. |
| 3 | History count: only the issue, or loaded on arrival like Runs? | The number never lies: read on arrival as Runs does, refreshed after a successful Save version (and Restore, Deprecate), nothing else re-renders or reloads, zero shows no number as Runs does today. | Andy: "es importante que la pantalla no mienta"; a count that is blank until History is opened is a lie by omission. |
| 4 | Where does the Restore box sit? | At the top of the version detail, under the head, max 520px wide; Open read-only and Restore are hidden while the box is open (R1). | States hide actions rather than disable them (design system line 90); the box reads as one unit near its title. |
| 5 | Chart size rule | One CSS pixel per viewBox unit: the SVG's viewBox width follows the measured container width, the recipe's height is kept, labels stay at their 10–11px. Applies wherever `@helios/ui/charts` draws (Document, Editor, Runs, view profile). | One rule in the library; the Document column at 1060px no longer scales 10px labels to 16px. |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/mockups/analysis/build_analysis.py`, `docs/design/mockups/analysis/*.dc.html`, `canvas.json` | The official canvas sources: two-line block head, new artboards, charts at scale, the Working copy row | `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/artboard-contract.md`, `.claude/workflow/features/analysis-ui-polish/proposal.py` |
| `docs/design/modules/02-analysis/brief.md`, `docs/design/05-pending.md`, `docs/design/03-artifacts.md` | Decision log, rows 16 and 109, registry version | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/design-brief/SKILL.md` |
| `packages/ui/src/components/list-detail/` | Stacked header layout (meta row + actions, title below) with fixture and story | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` |
| `packages/ui/src/components/confirm-box/` | Compact box | same |
| `packages/ui/src/components/chart/` (`chart-plot.tsx`, `chart-geometry.ts`, `chart-from-spec.tsx`) | Charts at one CSS pixel per unit | same, `docs/decisions/0012-helios-ui-component-library.md` |
| `apps/web/src/pages/analyses/BlockDetail.tsx`, `blocks.ts`, `RowMenu.tsx` | Block head and ⋯ menu | `docs/design/modules/02-analysis/brief.md` point 4, `docs/modules/02-analysis/analysis-workbook/brief.md` |
| `apps/web/src/pages/analyses/VersionList.tsx`, `VersionDetail.tsx`, `RestoreBox.tsx`, `PublishDetail.tsx`, `DeprecateBox.tsx` | Working copy row, Restore and Deprecate boxes | `docs/modules/02-analysis/analysis-versions/brief.md` |
| `apps/web/src/stores/analyses.ts`, `apps/web/src/pages/analyses/AnalysisViewsLine.tsx`, `HistorySegment.tsx` | History count | same, `apps/web/README.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-folded` | The official Analysis canvas sources, brief, pending rows and registry carry the decided states | 2 |
| `02-block-head` | #41: the block head in two lines, five actions visible, the rest under ⋯ | 2 |
| `03-history-polish` | #33, #35, #34: the Working copy row, the compact confirmation box, the History count that never lies | 3 |
| `04-chart-scale` | #53: charts at the page's scale wherever the library draws them | 1 |

## Design gaps recorded

None. Every state was decided on the proposal canvas https://claude.ai/artifact/QbUFswisJd3fo7NdoECQCa (artboards H1–H3, R1–R2, D1; its generator is `proposal.py` in this folder) and lands on the official canvas in epic 01; the proposal canvas is deleted after epic 01. Pending row 16 moves to "in progress" (Restore and Deprecate drawn; the block error state still undrawn) and row 109 loses its `History.dc.html` caveat.

## Open questions

None. The briefing does not end with open questions.
