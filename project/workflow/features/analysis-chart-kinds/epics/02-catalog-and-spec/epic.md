# Epic 02 · Catalog and spec

Feature: `analysis-chart-kinds` · Status: see `state.json`

## Goal

One catalog in the component library names the fifteen chart kinds, their shape of data and the columns each requires. The chart spec, the JSON Schema the service embeds and a catalog file for other consumers are generated from it, and the library can say why a dataset does not fit a kind.

## Why this is one testable unit

A person runs two commands and reads two generated files: the schema lists fifteen kinds and the cases file has a passing and a failing case for each.

## Start

Nothing to start. Look at the files in `/home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds`.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · The generated schema lists the fifteen kinds

- Given: the worktree with dependencies installed
- When: you run `pnpm --filter @helios/ui check` and open `packages/ui/schemas/chart-catalog.v1.json`
- Then: the check is green and the file lists exactly: line, area, stacked-area, bar, stacked-bar, horizontal-bar, bar-line, scatter, bubble, histogram, box-plot, heatmap, funnel, waterfall, control, each with a shape, a use and the columns it requires

### S2 · The data rules know every kind

- Given: the same worktree
- When: you run `pnpm --filter @helios/ui exec vitest run src/components/chart`
- Then: green; `packages/ui/schemas/chart-data-cases.v1.json` holds, for each of the fifteen kinds, a case that can be drawn and a case that cannot with its issues

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-kind-catalog-and-spec` | L | `01-decisions-on-record/01-adr-rule-and-brief` | Catalog of kinds by shape, spec built from it, generated schema and catalog file |
| `02-data-rules-by-shape` | M | `02-catalog-and-spec/01-kind-catalog-and-spec` | Data rules per shape in the library and the shared cases file |
