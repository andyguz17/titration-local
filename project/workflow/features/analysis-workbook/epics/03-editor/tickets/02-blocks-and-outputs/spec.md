# Ticket 02 · Block list and the selected block with its outputs

Feature: `analysis-workbook` · Epic: `03-editor` · Size: M · Depends on: `03-editor/01-route-head-and-store`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" points 4 and 5, "Patterns fixed here" 1, 2, 3, 7; "States" (Empty draft, Not in document); `docs/design/05-pending.md` rows 56, 57, 85
- `docs/design/mockups/analysis/Workbook-Editor.dc.html` (chart selected), `Workbook-Editor-Python.dc.html` (three outputs behind a segmented control), `Workbook-Editor-State.dc.html` (rows out of the Document), `Create-First.dc.html` (block 1 out of the Document, never run)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract (`Block`, `Output`), Decision 6
- `apps/web/src/pages/analyses/` (previous ticket), `apps/web/src/stores/analyses.ts`
- `packages/ui/src/components/block/block.tsx` (`Block`, `BlockLead`, `BlockBody`, `BlockOutputs`, `BlockOutput`, `BlockTable`, `StaleLine`), `item/list-row.tsx`, `list-detail/`, `chart/chart-from-spec.tsx` (`@helios/ui/charts`), `stat/stat.tsx`, `document-view/document-view.tsx` (`DocumentProse` for commentary), `tabs/segmented.tsx`, `dropdown-menu/`

## Requirement

The Blocks segment of the list and the selected block on the right, read from the store:

- List rows, as drawn: the number, the type label (Commentary, Query, Compute, Chart, Measure), the title, and a meta line: the block's `summary` when it has one; "Not run yet" for a query, compute, chart or measure with none; no meta for a commentary with none. The right edge carries the mark "Not in document" when `inDocument` is false. The selected row is `aria-current`; selecting writes `?block=` to the URL through the store and the shell. The first block is selected by default. The Data segment of the list shows, for now, the names of the analysis's views as plain rows (epic 05 replaces it).
- Detail, without a frame: the label "N · <Type>" with a flag slot (used by tickets 03 and 07), the title, then the body by type: a commentary renders its `code` as markdown prose (`DocumentProse`); the other types render their outputs: one output directly, several behind a square segmented control with the output titles. By kind: `table` as `BlockTable` with a footer "<rows shown> of <totalRows> rows" (tabular figures, thousands separators); `chart` through `ChartFromSpec`; `measures` as a stat strip (`StatTile*`), value with unit and the delta with sign and basis when present. Every output ends with its source line "Output <output> · run <date and time in the 2026-10-06 04:12 style> · <version> · data as of <date and time in the 2026-10-06 04:12 style>" (`StaleLine` or the part the skill maps for a source line; version null renders "no version").
- A block with no outputs that is not a commentary shows the empty result area of pending row 85: "Not run yet" and "This block has no result. Running arrives with the engine."
- The actions row of the detail, as drawn, with these controls in this order: Add to document or Remove from document (first; wired in ticket 04, rendered now and inert), Add block after (a `DropdownMenu` with Commentary, Query, Compute, Chart, Measure; wired in ticket 05), Move up, Move down, Delete (ticket 05), Run block disabled with the hint "Arrives with runs". Show code and the code editor arrive in ticket 03 (render the Show code toggle inert now).
- The prev/next footer of the detail as drawn ("<next block title> ›" and "‹ <previous>") selects the neighbour.
- Markdown rendering for commentary: paragraphs, lists, emphasis and links only; no raw HTML (sanitised).

## Acceptance

1. Given the seeded analysis, then the list shows nine rows: "1 Commentary Why pending tests at discharge matter", "2 Query Pending tests in the period 3,917 rows · 0.8 s" with "Not in document" at the right edge, "3 Compute Summary measures 8 measures · output summary", …, "9 Measure Published outputs 4 outputs"; row 1 selected; the detail shows "1 · Commentary", the title and two paragraphs of prose.
2. Given row 2 selected, then a table of 5 rows with 9 columns and the footer "5 of 3,917 rows", and the source line "Output pending · run 2026-10-06 04:20 · v1.2.0 · data as of 2026-10-06 04:12".
3. Given row 6 selected, then a line chart with 13 points on the x axis of weeks; row 9 selected, then four stat tiles.
4. Given a block whose stored run has several outputs (the seed carries one per block; the page test proves this with a fixture of three outputs), then a square segmented control with the three titles and one output shown at a time.
5. Given "Pending by Weekday" opened, then block 1 shows "Not run yet" with "This block has no result. Running arrives with the engine." and its row meta reads "Not run yet".
6. Given the actions row, then Run block is disabled with the hint; "Add block after" opens a menu with the five types; the next/previous footer moves the selection.

## Constraints

- From ticket 01/04: the service returns a chart output as the stored ChartSpec with each series' rows inlined as `series[i].data`; the strict `@helios/ui/charts` schema rejects that key, so separate the data from the spec before validating and pass the data the way `@helios/ui/charts` expects.
- Build only what the artboards draw, plus pending row 85 as recorded; no frames around the detail; one output shown at a time.
- Charts only through `ChartFromSpec` from `@helios/ui/charts`; the spec is validated, a failing spec shows the chart part's own error, never a crash.
- Tabular numbers, thousands separators, the design system's date format.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report (a markdown renderer counts as one: prefer what `@helios/ui` or the repo already uses; if none exists, state the choice).

## Out of scope

- Show code and editing (ticket 03); in and out of the Document (04); add, delete, move (05); the Data segment catalog (epic 05); the clinical draft marker (epic 07).
- Stale, running, failed states; the ✦ N marker; Ask ⌘I.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: page tests for the rows, the meta rules, the mark, each output kind, the segmented outputs fixture, the empty result area and the footer navigation.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
