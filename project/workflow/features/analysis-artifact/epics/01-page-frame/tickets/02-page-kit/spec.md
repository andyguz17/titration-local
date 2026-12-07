# Ticket 02 · The page kit

Feature: `analysis-artifact` · Epic: `01-page-frame` · Size: M · Depends on: none

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/README.md` ("Fidelity", "Rules"), `packages/ui/tsdown.config.ts`, `packages/ui/src/charts.ts` (how a separate entry is made)
- `docs/design/mockups/conversation-first/project/Artifact-Source.dc.html` (the page as code) and `Artifact-Open.dc.html` (how it looks)
- `packages/ui/src/components/stat/`, `chart/chart-from-spec.tsx`, `chart/chart-catalog.ts`, `table/`, `benchmark-table/inline-bar.tsx`, `primitives/skeleton.tsx`, `form-controls/select.tsx`, `views-line/`

## Requirement

`@helios/ui` gains the entry `@helios/ui/page` (`src/page.ts`, a tsdown entry, an `exports` block, and the test alias in `apps/web/vitest.config.ts`): what the Assistant writes a page with. Components live under `packages/ui/src/page/`.

The data of a page comes from `useCalculation(name, parameters?)`, which returns a calculation result: `status` (`loading`, `ok`, `failed`, `none`), `rows`, `row` (the first row), `rowCount`, `reason`, `details`, `dataAsOf`, `isNew`, and `refresh()`. The hook reads a `PageBridge` context; the entry exports the provider so the frame, the stories and the tests supply it.

Exports:

| Export | What it is |
|---|---|
| `AnalysisPage` | The page: `title`, `lede`, children |
| `Sentence` | A line of prose; `data` optional |
| `StatRow`, `Stat` | Numbers under a hairline and a small label, on `StatStrip` and `StatTile`: `label`, `data` with `field`, or a plain `value`; `unit`, `sub` |
| `Chart` | A chart of the catalog: `kind`, `title`, `data`, `x`, `y`, `series`; it builds the specification `ChartFromSpec` draws |
| `LineChart`, `BarList` | The two A7 draws: `title`, `data`, `x`/`y` and `label`/`value` |
| `DataTable` | `title`, `data`, `columns`; virtual rows on `Table` and `TableVirtualBody` |
| `Select`, `PeriodPicker`, `Button` | Controls a page places: `label`, `value`, `onChange`; `Select` takes `options` as an array or as `data` with `field`; `PeriodPicker` takes and returns `{ start, end }` as dates |
| `useCalculation`, `PageBridge` | The hook and its provider |

Every component that takes `data` shows, from the result's status and with no code from the page: `loading`, the library's still `Skeleton` in its place under its label or title; `none`, the text "Not calculated"; `failed`, "This part could not be calculated." followed by the reason, a Try again button that calls `refresh()`, and Show details when there are details; `ok` with no rows, "No rows". When the result's `isNew` is true the label or title carries the mark "New". `data` may also be a plain array, which is always shown as ready.

Stories under `Page/<Export>`, each with Ready, Loading, Not calculated, Failed and New where they apply, tagged `inferred`. One line per export in the component table of `.agents/skills/ui/SKILL.md` and in `packages/ui/README.md`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the built library, then `@helios/ui/page` exports exactly: `AnalysisPage`, `Sentence`, `StatRow`, `Stat`, `Chart`, `LineChart`, `BarList`, `DataTable`, `Select`, `PeriodPicker`, `Button`, `useCalculation`, `PageBridge`.
2. Given a `Stat` whose data has status `loading`, then its label is shown with a skeleton and no value; `none` shows "Not calculated"; `failed` with reason "Timed out after 30 s" shows "This part could not be calculated. Timed out after 30 s" and a Try again button whose click calls `refresh`; `ok` shows the field's value with its unit.
3. The same four states hold for `Chart`, `LineChart`, `BarList` and `DataTable`, under their title.
4. Given a result with `isNew` true, then the component's label or title carries "New".
5. Given a `Chart` with a `kind` that is not in the chart catalog, then it shows the catalog's own error and the rest of the page is drawn.
6. Storybook lists `Page/Stat`, `Page/Chart`, `Page/LineChart`, `Page/BarList`, `Page/DataTable`, `Page/Select`, `Page/PeriodPicker`, `Page/AnalysisPage`, and `Page/Stat` has the stories Ready, Loading, Not calculated, Failed and New.

## Constraints

- Tokens only, light and dark from the same tokens, no hex (`ui` skill).
- Numbers sit under a hairline and a small label, never in a filled card (owner, 2026-11-17).
- The skeleton does not move: the library's `Skeleton` as it is.
- Charts go through `ChartFromSpec` and the chart catalog (ADR 0030); no second chart engine.
- The kit has no network call, no store and no import from `apps/web`.
- Copy is exactly as written above; sentence case.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The list of the kit for the Assistant (`03-page-scope`).
- The frame and the real bridge (`01-artifact-frame`, `05-panel/02-live-fill`).
- The header, the row and the file view (`04-product-parts`).
- A design-system preview or a fidelity fixture: these parts have no preview to compare with (pending rows 232, 257).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
