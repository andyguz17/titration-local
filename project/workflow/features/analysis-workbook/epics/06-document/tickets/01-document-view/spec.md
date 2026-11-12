# Ticket 01 · The Document view

Feature: `analysis-workbook` · Epic: `06-document` · Size: M · Depends on: `03-editor/02-blocks-and-outputs`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 7 (the index sits on the left: pending row 21 overrides "right"); `docs/design/05-pending.md` rows 21, 57
- `docs/design/mockups/analysis/Workbook-Document.dc.html`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract (web routes), Decision 6
- `apps/web/src/pages/analyses/` (the analysis page, its head and views line from epic 03), `apps/web/src/stores/analyses.ts`, `apps/web/src/shell/router.tsx`
- `packages/ui/src/components/document-view/document-view.tsx` (`DocumentView`, `DocumentSection*`, `DocumentProse`, `DocumentSources*`, `DocumentIndex*`, `useDocumentActiveSection`), `chart/`, `stat/`, `block/block.tsx` (`BlockTable`)

## Requirement

`/analyses/:id/document` renders the analysis as the reading page of `Workbook-Document.dc.html`:

- The same head and views line as the Editor (the segmented control with Document pressed; Editor links to `/analyses/:id/editor`); below, `DocumentView` with the index on the left (`DocumentIndex*`, one entry per in-document block, the active one following the scroll through `useDocumentActiveSection`) and the reading column: the source line (`DocumentSources`) "<title> · <version or "no version"> · run <date and time in the 2026-10-06 04:12 style> · data as of <date and time in the 2026-10-06 04:12 style>" (no run: "<title> · not run yet"), then one `DocumentSection` per block with `inDocument` true, in position order, each with the block's title as its heading and its content: a commentary's prose (markdown, same renderer as the Editor), a table (`BlockTable`, with "<rows> of <totalRows> rows"), a chart (`ChartFromSpec`), measures (the stat strip); several outputs render one after another; a block with no outputs renders the heading and "Not run yet". No code, no actions, no meta lines, no frames.
- Blocks out of the Document do not appear, in the index or in the column. An analysis with no in-document block shows the source line and "Nothing in the Document yet. Add blocks to it from the Editor." with a link to the Editor.
- `draftCode` of a commentary is shown as its prose when present (the Document reads the same working copy the Editor shows); the Unsaved changes mark appears in the head as in the Editor.
- The store already holds the analysis; the page reads it and loads when needed; the same loading, error, unavailable and not-found states as the Editor.

## Acceptance

1. Given the seeded analysis, when `/analyses/<id>/document` opens, then Document is pressed, the source line reads "Tests Pending at Discharge · v1.2.0 · run 2026-10-06 04:20 · data as of 2026-10-06 04:12", the index lists eight entries (blocks 1, 3, 4, 5, 6, 7, 8, 9 by title), and the column shows eight sections in that order: two paragraphs, eight stat tiles, a table, a table, a line chart, a 20-row table, the recommendations prose, four stat tiles; no "Show code", no SQL, no Python anywhere on the page.
2. Given the page scrolled to the chart, then the index marks "Weekly pending rate"; clicking an index entry scrolls to its section.
3. Given block 3 taken out of the Document from the Editor, then the Document has seven sections and seven index entries.
4. Given "Weekend discharges" (one block, out of the Document), then the empty text with the link to the Editor.
5. Given a commentary edited in the Editor (unsaved), then the Document shows the edited prose and the head's "Unsaved changes".

## Constraints

- Build what `Workbook-Document.dc.html` draws with the index on the left (pending row 21); the reading width and full-width figures as drawn.
- No code of any kind on the page; no actions beyond the head and the segmented control (Edit on hover is the next ticket).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Edit on hover and the default view by lifecycle (next ticket).
- Export, Pin to a report, value chips (Report).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: page tests for the source line, the index, the section order and contents, the exclusion of out-of-document blocks, the empty text, the unsaved prose.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
