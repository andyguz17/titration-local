# Ticket 04 · Retire the own-SVG charts

Feature: `analysis-chart-kinds` · Epic: `03-adapter-and-gallery` · Size: M · Depends on: `03-adapter-and-gallery/02-remaining-kinds`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 2, 3, 13)
- `.agents/skills/ui/SKILL.md` (component table at l.49 "Keep this section current", l.70 chart exports, l.74 fidelity)
- `packages/ui/src/components/chart/` (`line-chart.tsx`, `bar-chart.tsx`, `chart-geometry.ts`, `chart.fixture.tsx`, stories), `packages/ui/src/charts.ts`, `packages/ui/README.md`
- `services/titration/README.md` chart section (l.237) for wording that names the old charts

## Requirement

Nothing of the previous approach stays.

- Delete the own-SVG chart components (`LineChart`, `BarChart`, `StackedBarChart`), the geometry recipes (`chartRecipes`, `defaultRecipes` and the recipe names) and their tests and stories. Find every importer first (AGENTS.md rule 2) and move it to `ChartFromSpec`.
- `d3-scale` and `d3-shape` leave `packages/ui/package.json` if nothing else uses them.
- Fidelity: the `ChartFrame` fixture keeps checking the frame (title, caption, spacing) and no longer pixel-compares a plot; no chart plot is pixel-diffed anywhere.
- Documentation follows the code: the chart exports and the component table in `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` and the chart section of `services/titration/README.md` describe the catalog, the adapter and the gallery, and no longer name the removed components.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given `packages/ui/src/components/chart/`, then `line-chart.tsx`, `bar-chart.tsx` and `chart-geometry.ts` do not exist.
2. Given `packages/ui/src` and `apps/web/src`, then nothing outside `recharts.tsx` mentions `LineChart`, `StackedBarChart`, `chartRecipes` or `defaultRecipes`.
3. Given `.agents/skills/ui/SKILL.md` and `packages/ui/README.md`, then they name `ChartFromSpec` and the `Charts/Catalog` gallery and do not name `StackedBarChart`.
4. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

## Constraints

- `ChartFromSpec` and `ChartFrame` keep their exported names; `apps/web` must keep building.
- `recharts.tsx` and the `recharts` optional peer stay.
- Comments and docs must stay true (rule 13).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Behaviour changes in `apps/web` (epic 05).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
