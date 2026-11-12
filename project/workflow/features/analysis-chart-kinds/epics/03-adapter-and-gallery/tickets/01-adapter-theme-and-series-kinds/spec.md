# Ticket 01 · Adapter, theme and the series kinds

Feature: `analysis-chart-kinds` · Epic: `03-adapter-and-gallery` · Size: L · Depends on: `02-catalog-and-spec/02-data-rules-by-shape`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 1, 2, 9, 13)
- `.agents/skills/ui/SKILL.md` (l.33 tokens never hex, l.42, l.70, l.101–104)
- `docs/decisions/0030-echarts-behind-a-chart-adapter.md`
- `docs/design/01-design-system.md` l.39 and §7 (series order, rate axes, trust caption), `docs/design/mockups/design-system/components/ChartFrame/README.md`
- `packages/ui/src/components/chart/` (`chart-from-spec.tsx`, the catalog from epic 02, `chart-spec.ts`), `packages/ui/src/charts.ts`, `packages/ui/package.json`
- Apache ECharts documentation for the installed version (tree-shakable `echarts/core` imports, `SVGRenderer`, theme registration): look it up, do not rely on memory

## Requirement

Draw chart specs with Apache ECharts through one adapter, and make `ChartFromSpec` use it.

- The adapter is the folder `packages/ui/src/components/chart/echarts/`. It is the only place in the repository that imports `echarts`. It takes a validated spec with its rows and draws it; nothing outside the folder sees an ECharts type or option.
- `echarts` becomes a dependency of `@helios/ui` (state it in the report for the pull request). Imports are modular (`echarts/core` plus the chart types and components the catalog uses) and the renderer is SVG.
- The theme is built from the design tokens at draw time: series colours `chart-1`…`chart-6` in the order the spec assigns them, text, axis, grid and surface colours, the type scale; light and dark follow the app's theme and switch without a reload. No hex or rgb literal in the folder.
- This ticket draws the seven kinds of the series shape: line, area, stacked-area, bar, stacked-bar, horizontal-bar, bar-line (one shared value axis; never a second axis). `references`, `annotations`, `partialField` and the y axis options that exist today keep their meaning.
- `ChartFromSpec` keeps its name, props and states: invalid spec → "This chart could not be drawn"; data that breaks the rules → "This chart's data could not be drawn" with the issues; the frame, title, description, footnote and trust caption stay as they are. A kind the adapter does not draw yet shows the invalid-spec state.
- No animation on first draw (charts are read, not watched) and the chart resizes with its container.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the worktree, when `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` run, then both exit 0.
2. Given the repository, when it is searched for imports of `echarts`, then every hit is under `packages/ui/src/components/chart/echarts/`.
3. Given the adapter folder, then it contains no hex or rgb colour literal.
4. Given the adapter tests (`pnpm --filter @helios/ui exec vitest run src/components/chart/echarts`), then they are green and their verbose output names each of the seven series kinds; each test renders the kind and finds an `svg` element.
5. Given `packages/ui/package.json`, then `echarts` is listed under `dependencies`.

## Constraints

- Decision 3 of the brief: the adapter is replaceable; the catalog, spec and data rules do not import from the adapter folder (the dependency points one way).
- Design system: no gradients, no 3D, no dual axes, at most six series, tokens only.
- Keep `line-chart.tsx`, `bar-chart.tsx` and `chart-geometry.ts` compiling if anything still imports them; their removal is ticket 04.
- The selection of a point (`interaction`, used by `apps/web` `SelectableChart`) must not crash; its full behaviour on the new renderer is `05-editor-draws-and-selects/02-select-a-mark`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The other eight kinds (ticket 02), the gallery (ticket 03), removing old files (ticket 04).
- `recharts.tsx` and the `recharts` peer dependency.
- Any change in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
