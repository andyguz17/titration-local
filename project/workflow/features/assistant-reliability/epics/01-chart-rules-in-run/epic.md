# Epic 01 · Chart rules in the run

Feature: `assistant-reliability` · Status: see `state.json`

## Goal

A chart that the page cannot draw no longer passes its run. The run applies the same data rules the page applies when it draws (unique row ids, finite numbers, rates within range, bars at zero or more, values inside an explicit domain, budgets) and fails the block with the same reasons, in the same words. The page and the service agree because one shared file of cases proves both validators give the same verdicts. A result with no "data as of" date shows no date line instead of "NaN-NaN-NaN NaN:NaN".

## Why this is one testable unit

The entry points are the runs endpoints and the Editor. A person creates an analysis with a query that repeats a category and a chart on it, runs it, and sees the chart block failed with the reason the page used to show after a successful run. They open the Editor and see no NaN in any source line.

## Start

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker and the .NET 10 SDK.

```sh
pnpm --filter @helios/ui test
pnpm --filter @titration/titration test
cd apphost && aspire run
```

Open: `http://localhost:5174/analyses`. Ready when: `GET http://localhost:5162/health` answers 200 and the web lists the analyses.

## Scenarios

### S1 · A chart with repeated ids fails its run

- Given: an analysis with a query block whose first line is `-- output: dup` and whose SELECT returns two rows with the same category `a`, and a chart block of kind `bar` on `dup` with `x.field` `k` and one series on `v`
- When: the person clicks Run in the head and waits for the run to end
- Then: the query block shows 2 rows; the chart block shows a failure whose text starts with `Chart data cannot be drawn` and contains `Row id "a" repeats`; the run in Runs is failed; no chart is drawn anywhere for that block.

### S2 · A healthy chart still draws

- Given: the same analysis with the query changed to return `a` and `b`
- When: the person clicks Run
- Then: the chart block draws two bars; the run is ok.

### S3 · Both validators agree

- Given: the worktree checked out
- When: the person runs `pnpm --filter @helios/ui test` and `pnpm --filter @titration/titration test`
- Then: both are green, and each suite reports a test that runs every case of `packages/ui/schemas/chart-data-cases.v1.json`.

### S4 · No NaN in a source line

- Given: a block whose result has no data-as-of date (a run made while the data source did not report one)
- When: the person opens the block in the Editor
- Then: the source line under the result shows the run and the version but no `data as of` words; nowhere on the page is `NaN` printed.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-shared-chart-data-cases` | M | none | One JSON file of chart data cases next to the chart schema; the TypeScript validator is proven against every case |
| `02-chart-data-rules-in-the-run` | M | `01` | The chart executor applies the same rules and fails the block with `Chart data cannot be drawn` and the case's reasons; compute charts included; the C# tests run the same file |
| `03-data-as-of-omitted-when-missing` | S | none | A missing or invalid data-as-of value omits the words instead of printing NaN, in block source lines and the views line |
