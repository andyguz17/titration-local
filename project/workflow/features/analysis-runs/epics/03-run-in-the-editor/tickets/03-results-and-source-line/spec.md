# Ticket 03 · Results and the source line

Feature: `analysis-runs` · Epic: `03-run-in-the-editor` · Size: M · Depends on: `03-run-in-the-editor/02-run-and-progress`

## Read first

- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 5 (one output shown directly, several behind a segmented control titled from the code), "Patterns fixed here for every module" item 5 (runs named by when they ran, id as small text)
- `docs/design/mockups/analysis/Workbook-Editor-Python.dc.html` (segmented "By service line / By provider / By patient type", source line "Output by_provider · Run run_01JA7Q… · v1.3.0 · data as of 2026-10-06 04:12"), `Workbook-Editor.dc.html` (source line under the chart), `docs/design/05-pending.md` rows 56, 57 (contrast of dimmed results)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 3, 5 and the Contract section
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/analyses/BlockOutputView.tsx`, `blocks.ts` (`sourceLineText`, `splitChart`), `BlockDetail.tsx`, `AnalysisDocument.tsx`, `document.ts` (`documentSourceLine`)
- `packages/ui/src/components/block/block.tsx` (`BlockOutputs`, `BlockOutputsItem`, `BlockOutput`, `BlockTable`), `source-line/`, `chart/chart-from-spec.tsx`, `stat/`

## Requirement

Results come from runs and every output names its source:

- `BlockOutputView` reads `block.result` (ticket 02/01's `BlockResult`): one output renders directly; two or more render behind the square `Segmented` control with the outputs' titles in the order the code emitted them, the first selected; the selection is per block in the store (not in the URL). Tables through `BlockTable` with "N rows" and "showing the first 2,000" when truncated (the payload's `truncated`), charts through `ChartFromSpec` with the datasets of the payload, measures through `StatStrip` and `StatTile` with unit and value, tabular figures.
- The source line under every output, through `SourceLine`: "Output <name> · Run <weekday Mon DD · HH:MM in the Organization's zone> <id as small text through SourceLineCode> · <version or nothing when null> · data as of <date and time>" (the run is named by when it ran, with its id small, as the pattern fixes; the artboard's `run_01JA7Q…` is the small id). `ranAt` is the run's `startedAt`.
- A block whose `result` is null shows the empty result area of pending row 95 ("Not run yet", "This block has no result. Run block to see one.") with the new second sentence replacing "Running arrives with the engine".
- The Document view renders the same outputs and source lines for blocks in the Document (`AnalysisDocument.tsx` reuses `OutputResult`); a block without result reads "<title> · not run yet" as today.
- The row data line of a finished block: tables "N rows · M s"; measures "N measures · M s"; charts "chart · M s"; several outputs "N outputs · M s".
- Dimmed results (running or stale) keep contrast within the design system's tokens (pending row 57): use the library's `Dim` and fix the token in `packages/ui` with a fidelity test if the contrast is under 4.5:1 for body text.

## Acceptance

1. Given the TPAD analysis run ok, when block 4 is selected, then a segmented control "By provider | Trend" (the titles its code gives), each with a table and a source line "Output by_provider · Run <date> · v1.2.0 · data as of <date>" and "Output trend …"; block 2 shows one table and "Output pending …"; block 6 a line chart of 13 or 14 points; block 9 four stat tiles with units.
2. Given the Document view, then blocks in the Document show the same outputs and source lines.
3. Given a block never run, then "Not run yet" and "This block has no result. Run block to see one."
4. Given the page tests, then one, two and three outputs, each kind, and the null result render from a mocked analysis; the source line text is tested.
5. Given the data lines, then row 2 reads "N rows · M s" with N above 1,000 formatted with a thousands separator.

## Constraints

- Only `@helios/ui`; the segmented control is the only tab pattern; tokens; tabular figures; no custom CSS.
- Vocabulary: Output, Run, data as of, version (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The error row (04); Runs segment (epic 04); download (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and, if `packages/ui` changed, `pnpm --filter @helios/ui check`, `test`, `build` are green; the ui skill greps find nothing.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No protected health information, no secrets.
- Nothing committed; the report lists the files touched.
