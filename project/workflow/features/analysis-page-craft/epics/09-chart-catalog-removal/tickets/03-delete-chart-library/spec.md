# Ticket 03 · ECharts, the chart spec and the catalog are deleted

Feature: `analysis-page-craft` · Epic: `09-chart-catalog-removal` · Size: M · Depends on: `09-chart-catalog-removal/01-earlier-pages-show-rows`, `09-chart-catalog-removal/02-service-without-chart-rules`, `06-native-playbooks/06-kit-without-charts`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `packages/ui/src/components/chart/` (the `echarts/` adapter, `chart-spec.ts`, `chart-spec-fields.ts`, `chart-from-spec.tsx`, `chart-rows.ts`, `chart-marks.ts`, `chart-mark-layer.tsx`, `chart-legend.ts`, `chart-refusal-rules.ts`, `chart-samples.ts`, `chart-warm-up.tsx`, their tests and stories; `chart.tsx` holds the frame parts that stay)
- `packages/ui/src/charts.ts`, `packages/ui/package.json` (`echarts`, the `check` script that runs `scripts/chart-schema.mjs --check`), `packages/ui/scripts/chart-schema.mjs`, `packages/ui/schemas/`, `packages/ui/README.md`
- `.github/workflows/ci.yml` (lines 98 and 105: jobs triggered by `packages/ui/schemas/**`), `.agents/skills/ui/SKILL.md` (lines 77-83), `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (the leftover-wording grep)
- `docs/decisions/0030-echarts-behind-a-chart-adapter.md`, `0012-helios-ui-component-library.md`, `docs/decisions/README.md`

## Requirement

The ECharts adapter, the chart spec, the catalog, `ChartFromSpec`, the refusal rules, their tests, stories and schemas (`chart-spec.v1.json`, `chart-catalog.v1.json`, `chart-data-cases.v1.json`) are deleted, and `echarts` leaves `packages/ui/package.json` and the lockfile. `@helios/ui/charts` exports what remains: the frame parts, `Sparkline` and the library's own chart components. The schema script generates and checks `page-scope.v1.json` only. ADR 0030 is marked `Superseded by 0042`, ADR 0012 gets a dated line, and the `ui` skill and the library's README describe charts as they now are.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `git grep -i -l echarts -- ':!docs/decisions' ':!docs/design' ':!*.md'` lists nothing, and `pnpm-lock.yaml` has no `echarts` package.
2. `packages/ui/schemas/` holds no `chart-*.json`.
3. `pnpm install --frozen-lockfile && pnpm check && pnpm test && pnpm build` pass at the root.
4. ADR 0030's status line reads `Superseded by 0042` and the index says so.
5. The Storybook gallery has no `Charts/Catalog` and builds.

## Constraints

- Investigate before changing (AGENTS.md rule 2): grep the whole repo for every export removed and state it in the report.
- `d3-scale` and `d3-shape` stay: `Sparkline` and the own chart components use them.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing the look of the charts that remain.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
