# Epic 01 · Decisions on record

Feature: `analysis-chart-kinds` · Status: see `state.json`

## Goal

The repository says what was decided before any code changes: ECharts draws the charts behind an adapter, chart kinds are approved in the gallery and not artboard by artboard, the chart spec format is settled, and the roadmap shows the work as started.

## Why this is one testable unit

A person opens five documents and reads the decisions; nothing runs.

## Start

Nothing to start. Look at the files in `/home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds`.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · The ADR exists and amends 0012

- Given: the worktree on `feat/analysis-chart-kinds`
- When: you open `docs/decisions/0030-echarts-behind-a-chart-adapter.md`
- Then: it states that Apache ECharts draws the analysis charts, that it is confined to one adapter folder, that the spec stays Titration's, and that it amends ADR 0012; ADR 0012 points to it

### S2 · The rule and the brief carry the exception

- Given: the same worktree
- When: you read AGENTS.md rule 10 and the Decision log of `docs/design/modules/02-analysis/brief.md`
- Then: rule 10 has one sentence saying a chart kind needs a catalog entry and a gallery story instead of an artboard; the Decision log has a 2026-11 row saying the same; pending rows 18 and 158 read done; the #97 line of ROADMAP.md sits under Now

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-adr-rule-and-brief` | S | none | ADR 0030, AGENTS.md rule 10 sentence, Analysis brief Decision log, design system §7, pending rows 18 and 158, ROADMAP |
