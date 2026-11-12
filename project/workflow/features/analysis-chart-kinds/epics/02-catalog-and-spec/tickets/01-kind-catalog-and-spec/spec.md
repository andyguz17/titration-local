# Ticket 01 · Kind catalog and spec

Feature: `analysis-chart-kinds` · Epic: `02-catalog-and-spec` · Size: L · Depends on: `01-decisions-on-record/01-adr-rule-and-brief`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 1, 2, 3, 5, 9, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0030-echarts-behind-a-chart-adapter.md`
- `packages/ui/README.md` (l.60–82: generated schema, check)
- `packages/ui/src/components/chart/chart-spec.ts` (union at l.175–220, `superRefine`, `defaultRecipes`), `chart-spec.test.tsx`
- `packages/ui/scripts/chart-schema.mjs`, `packages/ui/schemas/chart-spec.v1.json`, `packages/ui/package.json` scripts

## Requirement

Replace the closed three-kind union with a catalog of chart kinds, the single source for everything that needs to know which kinds exist.

- The catalog has one entry per kind of the brief's "Chart catalog" table (line, area, stacked-area, bar, stacked-bar, horizontal-bar, bar-line, scatter, bubble, histogram, box-plot, heatmap, funnel, waterfall, control). An entry carries: `kind`, `shape` (series, points, distribution, matrix, steps, control), `use` (the "When to use" sentence), `requires` (the columns, as in the table) and the spec fields of its shape.
- The chart spec is built from the catalog: common fields unchanged, `schemaVersion` 1, the fields per shape exactly as named in the table. `line`, `bar` and `stacked-bar` accept what they accept today, minus the fields that only fed the geometry recipes (`layout`, recipe names), which are removed from the spec.
- `packages/ui/schemas/chart-spec.v1.json` is regenerated from it. A second generated file, `packages/ui/schemas/chart-catalog.v1.json`, has `schemaVersion: 1` and `kinds: [{ kind, shape, use, requires }]` in catalog order. `pnpm --filter @helios/ui build` writes both and `pnpm --filter @helios/ui check` fails when either is stale.
- Adding a kind of an existing shape is one catalog entry: no other list of kinds exists in `packages/ui/src/components/chart/chart-spec.ts` or the script.
- An unknown kind (for example `pie`) is still an invalid spec.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the worktree, when `pnpm --filter @helios/ui check` runs, then it exits 0.
2. Given `packages/ui/schemas/chart-spec.v1.json`, then the `kind` constants are exactly the fifteen kinds.
3. Given `packages/ui/schemas/chart-catalog.v1.json`, then it has fifteen entries, each with non-empty `kind`, `shape`, `use` and `requires`, and the shapes are series, points, distribution, matrix, steps and control.
4. Given a hand edit of `chart-catalog.v1.json`, when `check` runs, then it fails; after `build` it passes again.
5. Given the spec tests, when `pnpm --filter @helios/ui exec vitest run src/components/chart/chart-spec` runs, then it is green and covers: a valid spec of each kind parses, `pie` does not, `bar-line` without a line series does not, `stacked-area` with one series does not.

## Constraints

- No ECharts name, option or import in the catalog, the spec or the generated files (decision 3).
- Generated files are never hand-edited.
- The existing renderer (`chart-from-spec.tsx`) keeps compiling: for kinds it cannot draw yet it shows the existing "This chart could not be drawn" state. Do not add drawing in this ticket.
- `services/titration` embeds the schema: if a sample spec or fixture anywhere in the repo carries a removed field, fix that sample in this ticket and list it in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Data rules (ticket 02), drawing (epic 03), C# rules (epic 04), the skill (epic 06).
- Kinds outside the fifteen.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
