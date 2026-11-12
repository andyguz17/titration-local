# Ticket 01 · Shared chart data cases

Feature: `assistant-reliability` · Epic: `01-chart-rules-in-run` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 8, 13, 15)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/chart/chart-spec.ts` (`validateChartData`, `MAX_ROWS`, `MAX_POINTS`, `MAX_ISSUES`, the message strings)
- `packages/ui/src/components/chart/chart-spec.test.tsx` and `chart.test.tsx` (how the validator is tested today)
- `packages/ui/schemas/chart-spec.v1.json` and `packages/ui/scripts/chart-schema.mjs` (the shared schema and how it is produced)
- `packages/ui/README.md`

## Requirement

A single file `packages/ui/schemas/chart-data-cases.v1.json` holds the cases that define the chart data rules: for each case, a name, a chart spec, the datasets it names and the exact issues `validateChartData` must report (path and message), or an empty list when the chart can be drawn. The TypeScript validator in `packages/ui` is proven against every case by a test that reads the file, so the file is the contract the backend ticket ports.

The file covers at least one case per rule the validator has today:

- the dataset does not exist;
- more rows than the row budget; more marks than the mark budget (rows times series);
- a row that is not an object;
- a category that is not bounded text or a finite number; a category text longer than the limit;
- a repeated row id (the `x.field` by default, `x.idField` when given), the case of the request included: a week bucket repeated at the turn of a year;
- a series field missing from a row ("Missing: use null for a gap"); a value that is not a finite number or null;
- a value beyond the absolute limit; a rate given in percent outside 0 to 100; a rate given as a fraction outside 0 to 1;
- a negative value in a bar; a stacked total beyond an explicit domain; a line value outside an explicit domain;
- references, annotations and ticks that do not resolve;
- three healthy cases, one per kind (`line`, `bar`, `stacked-bar`), with an empty issue list;
- one case with more issues than `MAX_ISSUES`, proving the list is cut at that count.

Each case states its issues exactly as the validator writes them today: the `path` (for example `rows[10].week_start`) and the `message` (for example `Row id "2024-12-30" repeats`). The messages are the contract; the ticket changes none of them. If a rule has no message in the validator today, the case is added only when the validator has it.

The file carries a `schemaVersion` of 1 and a short `description` saying the file is read by the `@helios/ui` tests and the Titration run tests, and that a new rule is added here first.

## Acceptance

1. Given the worktree, when `pnpm --filter @helios/ui test` runs, then a test named for the cases file reads `packages/ui/schemas/chart-data-cases.v1.json`, runs `validateChartData` on every case and passes with every case's issues equal to the file's, in order and in words.
2. Given the file, when a person reads it, then every rule listed in the requirement has at least one case and the three healthy cases have an empty issue list.
3. Given a case whose `spec` is edited to name a dataset that does not exist, when the test runs, then it fails naming that case.
4. Given `pnpm --filter @helios/ui check`, then it is green.

## Constraints

- The file lives next to the chart schema in `packages/ui/schemas/`; nowhere else holds a copy (AGENTS.md rule 3).
- The validator's messages, paths and limits do not change in this ticket.
- Case names are plain English and unique; no view, column or analysis name from the product in them (`week_start`, `k`, `v` and similar neutral field names are fine).
- No protected health information or real-looking data in the cases.

## Out of scope

- Changing or adding a rule in `validateChartData`.
- Any C# code (ticket 02).
- Wiring the cases into the chart schema generator.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
