# Epic 05 · Docs

Feature: `analysis-row-windows` · Status: see `state.json`

## Goal

The roadmap and the workspace READMEs say what exists after this feature: tables served in windows, the rows route and its option, the HFS limit variable, the cut flag and what the Assistant reads.

## Why this is one testable unit

It is read in the files: `ROADMAP.md` has the line under Analysis with today's date, and each README names the new route, option or behaviour.

## Start

No server. Open the files in `/home/andres/Helios/titration/.claude/worktrees/analysis-row-windows`.

Open: `ROADMAP.md`. Ready when: the file opens.

## Scenarios

### S1 · The roadmap carries the line

- Given: `ROADMAP.md` in the worktree.
- When: you read the Analysis list of what is built.
- Then: one line says that result tables load their rows as you scroll and that a query over 100,000 rows says so, dated 2026-11, linked to issue #116; "Last updated" carries the date of the change.

### S2 · The READMEs are true

- Given: the READMEs of `services/titration`, `apps/web`, `packages/ui`, `services/mcp` and `infra/compose`.
- When: you search them for the rows route, `AnalysisRuns__RowWindowRows`, `HFS_SOF_SQLQUERY_MAX_ROWS`, the windowed table body and the table sample.
- Then: each is described where its workspace documents such things, and no sentence still says that a result reaches the page with every row.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-roadmap-and-readmes` | S | `04-assistant-reads-structure/01-mcp-table-sample`, `04-assistant-reads-structure/02-client-tool-cut` | The ROADMAP line and a pass over the READMEs |
