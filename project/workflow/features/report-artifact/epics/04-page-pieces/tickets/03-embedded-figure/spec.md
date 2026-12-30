# Ticket 03 · The figure of a report

Feature: `report-artifact` · Epic: `04-page-pieces` · Size: M · Depends on: `04-page-pieces/01-frame-single-piece`, `04-page-pieces/02-paper-number-slot`

## Read first

- `AGENTS.md` (rules 1, 9, 10, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 1, 5 and 7, the Givens on controls, kept results and the analysis deleted) and `docs/modules/03-report/report-artifact/brief.md`
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`, `packages/ui/README.md`
- Design: `docs/design/mockups/conversation-first/project/Report.dc.html` (the figure with its caption and the line "From the analysis ... · data as of ...") and `Report-Source-Deleted.dc.html` (the deleted form); until epic 01 lands they are in `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/proposal/project/`
- `packages/ui/src/components/figure/` (`BoundFigure`, `FigureTitle`, `FigureContent`, `FigureCaption`), `04-page-pieces/02-paper-number-slot/spec.md` (`RichText`'s `renderFigure`)
- `apps/web/src/artifact-frame/` as ticket 01 leaves it (`block`, `kept`, `onHeight`), `apps/web/src/pages/conversation/AnalysisPageFrame.tsx` (`PageNotShown`, the waiting form while the page draws) and `keptResult.ts`

## Requirement

**In `@helios/ui`** (`Figure` folder; the existing `Figure` and `BoundFigure` are extended, no parallel component): the figure of a report draws, in this order, the caption above (`FigureTitle`, the text of the `title "…"` of the figure line), a slot for embedded content (`FigureSlot`, the width of the page, no frame of its own, `FigureContent` rules of the flat variant) and, below it, the line (`FigureSource`):

- Current: "From the analysis <name as a link>, version N · data as of <date>".
- Deleted: the slot shows "The analysis this figure came from was deleted." in place of the content, and the line reads "From the analysis <name>, version N · deleted" with the name as plain text.

The line is 11 px muted with the name in the accent colour, the board's `.cv-doc__src`: it sits 6 px under the slot.

**In `apps/web`**: a part `ReportFigure` that is the slot's content for a figure of a report. It receives the report's resolved figure (the analysis `{id, title, version, dataAsOf}`, the block `{fingerprint, line, order}` of the pinned version, the page source of that version and its kept results, as the report read answers them, or marked `sourceDeleted`) and the figure's title, and:

- Shows the single-piece frame of ticket 01 (`ArtifactFrame` with `block`, `kept` and the current theme) sized by the height the frame reports: the iframe's height is the reported height, with no scrollbar inside it; the page does not jump when the height changes by less than 1 px.
- While the frame has not drawn: the waiting form the analysis panel shows while a page draws today (the skeleton of `analysis-page-craft`), at a height of 160 px.
- When the frame fails (a failed message of any kind, including `block`, or no answer in time): the failed form of the analysis frame, `ArtifactFallback`, with the title "This piece could not be shown" and the text "The analysis it comes from is kept as it was.", and no button. (The board does not draw this state; the copy is the analysis panel's wording adapted: inferred, pending row 294.)
- When the figure is `sourceDeleted`: no frame is made; the deleted form above.
- Gives the frame the report's data only: it never asks titration for a calculation, and it passes the page's default control values (nothing else).
- Fills `RichText`'s `renderFigure` for the figure lines of the report text; the link on the analysis name opens the analysis on the version the report uses: `/conversations/<this conversation>?analysis=<id>&version=<n>`, beside the same conversation (from `/library/reports/<id>` it opens the analysis's Library address; the caller gives the address).


## Acceptance

Observable statements; the validator checks them from the outside.

1. A report with a `::figure` line of one block of an analysis page with two blocks shows that block's text and values and none of the other block's text, no page title and no mark of a new component.
2. The caption is above the figure; the line below reads "From the analysis <name>, version N · data as of <date>" with the name a link to the analysis, the version the one the report was made from and the date the data date kept with the report.
3. The iframe has no scrollbar and its height follows the content: when the content is taller or shorter after a theme change or a width change, the iframe's height changes to match.
4. Switching between light and dark keeps the figure readable and the frame in the same theme as the page.
5. While the frame loads, the waiting form shows at 160 px; when the frame fails or reports `block`, the failed form with its title and text shows and no scrollbar or empty gap is left.
6. With the analysis deleted, the slot says "The analysis this figure came from was deleted.", the line reads "From the analysis <name>, version N · deleted" with no link, and no frame is made.
7. The figure makes no request to titration for a calculation result.
8. The `@helios/ui` parts have a fixture, a story (current, deleted, in light and dark) and a test; the existing `Figure` fixture keeps passing the fidelity check; the component table of `.agents/skills/ui/SKILL.md` has the new rows.

## Constraints

- A figure is the same piece of the analysis page, not redrawn and not a picture (feature decision 5); a piece that depends on the page's controls shows with the page's defaults (pending row 293).
- Copy exactly as above; the failed form's copy is inferred, pending row 294. Vocabulary: AGENTS.md rule 9.
- The frame's sandbox stays exactly `allow-scripts`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reading the report from the service, the report panel, versions, Source, Save (epics 02 and 05). This ticket gives `ReportFigure` its props from a caller and tests it with those.
- Moving a report to a newer version of the analysis; a notice that one exists (pending row 235).
- New figure kinds; tables as figures.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check|test|build` and `pnpm --filter @titration/web check|test` are green; the `Figure` fidelity check passes in both themes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
