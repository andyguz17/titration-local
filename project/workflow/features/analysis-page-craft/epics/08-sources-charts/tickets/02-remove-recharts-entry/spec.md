# Ticket 02 · The unused recharts entry leaves the library

Feature: `analysis-page-craft` · Epic: `08-sources-charts` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `packages/ui/package.json` (the `./charts/recharts` export, the optional peer and the dev dependency), `packages/ui/tsdown.config.ts`, `packages/ui/README.md`
- `packages/ui/src/components/chart/recharts.tsx`, `recharts.test.tsx`, `recharts.stories.tsx`, `chart-shadcn.test.tsx`
- `docs/decisions/0012-helios-ui-component-library.md`

## Requirement

The entry `@helios/ui/charts/recharts`, its source, tests and stories, the optional peer `recharts` and its dev dependency are removed. Nothing outside its own tests and stories uses it. The README and ADR 0012 get a dated line.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `packages/ui/package.json` names no `recharts`; the lockfile has no `recharts` package.
2. `pnpm --filter @helios/ui build` produces no `charts-recharts` file.
3. `pnpm install --frozen-lockfile`, `pnpm check`, `pnpm test` and `pnpm build` pass at the root for the workspaces that depend on `@helios/ui`.

## Constraints

- Investigate before changing (AGENTS.md rule 2): grep the whole repo, `apps/mvp` included, and state it in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- ECharts and the chart spec (epic `09-chart-catalog-removal`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
