# Epic 04 · The Assistant makes an analysis

Feature: `analysis-artifact` · Status: see `state.json`

## Goal

Asked a question about the hospital's data that deserves more than a sentence, the Assistant writes the calculations and the page of an analysis in that conversation, with no Plan to approve, and says in two sentences what it found, quoting only numbers it read from its calculations. Everything it had for the workbook's blocks is gone.

## Why this is one testable unit

A turn sent to the Assistant service and what titration holds afterwards: the stream of the turn shows what it did, and the analysis is there with its page and its calculations.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-artifact up
```

Open: the Assistant at http://localhost:3300. Ready when: `GET http://localhost:3300/health` answers 200.

## Scenarios

### S1 · Asked, it makes an analysis

- Given: a new conversation
- When: the person asks "How many patients do we have, by gender? Show it as an analysis."
- Then: the turn ends without asking for a Plan to be approved; the conversation has one analysis with a page and at least one calculation; the answer names numbers that the calculation's result holds

### S2 · Its tools are the new ones

- Given: the stack up
- When: the person reads what the Assistant can do (`GET /capabilities`)
- Then: the tools to write a page and a calculation are listed; no tool names a block

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-mcp-tools` | M | `02-analysis-model/03-write-page`, `03-calculation-runs/02-reads-refresh-and-limits` | The tools of a page analysis; the block tools leave |
| `02-authoring-skill` | M | `01-mcp-tools`, `01-page-frame/03-page-scope` | How the Assistant writes an analysis; no Plan by default; block skills leave |
