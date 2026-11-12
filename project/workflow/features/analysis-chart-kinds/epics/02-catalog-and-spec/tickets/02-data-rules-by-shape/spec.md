# Ticket 02 · Data rules by shape

Feature: `analysis-chart-kinds` · Epic: `02-catalog-and-spec` · Size: M · Depends on: `02-catalog-and-spec/01-kind-catalog-and-spec`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 1, 2, 9, 13)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/README.md` l.75 (a new rule is added to the cases file first)
- `packages/ui/src/components/chart/chart-spec.ts` (`validateChartData`, l.311–417), `chart-data-cases.test.ts`
- `packages/ui/schemas/chart-data-cases.v1.json` (keys `schemaVersion`, `description`, `cases[]` with `name`, `spec`, `datasets`, `issues`)

## Requirement

The library decides whether a dataset can be drawn by a spec, per shape of data and not per kind, with the rules of the brief's "Chart catalog" table (last column) on top of the ones that exist (field present, numeric, unique x ids, six series).

- The rules are attached to the shape in the catalog; a kind adds only what the table lists for it.
- `packages/ui/schemas/chart-data-cases.v1.json` keeps its structure and gains, for each of the fifteen kinds, at least one case that can be drawn (`issues: []`) and at least one that cannot, with the exact issue texts. The existing 33 cases stay and keep passing unchanged.
- Issue texts follow the existing ones: plain words, the row and field named (for example `rows[1].week: Row id "W1" repeats`).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the cases file, then every one of the fifteen kinds has a case with no issues and a case with issues.
2. Given the library tests, when `pnpm --filter @helios/ui exec vitest run src/components/chart` runs, then it is green.
3. Given the cases present before this ticket, then each still exists with the same `name` and the same `issues`.
4. Given `pnpm --filter @helios/ui check`, then it exits 0.

## Constraints

- The cases file is the contract shared with the run (`services/titration` reads the same file in its tests). After this ticket the titration test `ChartDataCasesTests` is red on the new cases until `04-run-validates/01-run-data-rules`; say so in the report and do not touch C#.
- No ECharts vocabulary in rules, issue texts or cases.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- C# rules, drawing, the skill.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
