# Ticket 03 · Gallery of chart kinds

Feature: `analysis-chart-kinds` · Epic: `03-adapter-and-gallery` · Size: S · Depends on: `03-adapter-and-gallery/02-remaining-kinds`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 9, 10 with the chart sentence, 13)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/chart/chart-from-spec.stories.tsx` (title `Charts/ChartFromSpec`, how stories pass a spec and rows)
- `packages/ui/README.md` (Storybook scripts)

## Requirement

The Storybook of `packages/ui` gets the gallery that is the visual reference of the chart catalog: title `Charts/Catalog`.

- One story per kind, named after the kind (`Line`, `Area`, `StackedArea`, `Bar`, `StackedBar`, `HorizontalBar`, `BarLine`, `Scatter`, `Bubble`, `Histogram`, `BoxPlot`, `Heatmap`, `Funnel`, `Waterfall`, `Control`), so the story ids are `charts-catalog--<kind>`.
- Two overview stories: `AllKinds` (`charts-catalog--all-kinds`) draws the fifteen in catalog order, each under its kind name and its "When to use" sentence from the catalog; `AllKindsDark` (`charts-catalog--all-kinds-dark`) draws the same on the dark theme.
- The stories are generated from the catalog: a kind added to the catalog appears in `AllKinds` without editing the story file's list. Sample rows are fictional, plausible hospital numbers (stays per week, length of stay, weekday by hour), with no person-level data.
- The stories of `Charts/ChartFromSpec` that show states (invalid spec, missing dataset, invalid values) stay; the ones that showed recipes of the old geometry are removed.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given Storybook, when `iframe.html?id=charts-catalog--<kind>&viewMode=story` is opened for each of the fifteen kinds, then the page has an `svg` wider than 300 px and no text "could not be drawn".
2. Given `charts-catalog--all-kinds`, then the page has fifteen charts and shows the fifteen kind names.
3. Given `charts-catalog--all-kinds-dark`, then it has fifteen charts and the surface behind them is dark (not white).
4. `pnpm --filter @helios/ui check` exits 0.

## Constraints

- Stories compose `ChartFromSpec`; no story imports from the adapter folder or from `echarts`.
- Text in English, product vocabulary.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New components, docs pages, artboards or canvases.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
