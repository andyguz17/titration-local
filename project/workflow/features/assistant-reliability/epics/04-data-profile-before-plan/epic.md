# Epic 04 · Data profile before the Plan

Feature: `assistant-reliability` · Status: see `state.json`

## Goal

A Plan with steps is built on evidence. One call gives the Assistant a profile of every view the Organization has: columns with their type and meaning, how filled each one is, how many distinct values it holds, the date range of the period column, the row count and the data-as-of date. The service refuses a Plan with steps until that profile was read in the turn, so no step promises a split by a column that is empty, and the profile goes to the block author as context for every step.

## Why this is one testable unit

The entry points are the new endpoint, the MCP tool and the Conversation on New analysis. A person reads the profile with curl and sees a view's empty column at 0 percent. They describe an analysis to the Assistant and see the profile read before the Plan appears, and no step on an empty column.

## Start

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/titration test
pnpm --filter @titration/mcp test
pnpm --filter @titration/assistant test
cd apphost && aspire run -- --Assistant:Enabled=true
```

Open: `http://localhost:5174/analyses/new`. Ready when: `GET http://localhost:5162/health`, `GET http://localhost:5160/health` and `GET http://localhost:3000/health` answer 200.

## Scenarios

### S1 · One call, every view

- Given: the Northgate data loaded in HFS
- When: the person sends `GET /analyses/views/profile`
- Then: 200 with one item per view of `GET /analyses/views`, each with its row count, data as of, period column and date range when it has one, and every column with type, meaning, filled percent, distinct count and most common value; a column that is empty in every row shows filled percent 0.

### S2 · The Plan waits for the profile

- Given: New analysis, the Assistant open
- When: the person describes "labs that come back after the patient went home: how often, by unit and week, which labs, and how long they take" and watches the working trace
- Then: the profile tool runs before the Plan card appears; no step of the Plan names a split by a column whose filled percent is 0 in the profile; the Plan still ends with "Save version 0.1 and run the analysis".

### S3 · The service enforces it

- Given: the worktree
- When: the person runs `pnpm --filter @titration/assistant test`
- Then: it is green and includes a test that `confirm_plan` with steps, in a turn where the profile was not read, is refused with a sentence telling the model to read the data profile first.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-data-profile-endpoint` | M | none | `GET /analyses/views/profile`: every view of the Organization with its columns' fill, distinct count, ranges, row count and data as of |
| `02-data-profile-tool-in-mcp` | S | `01` | `titration_get_data_profile` in the MCP |
| `03-plan-needs-the-profile` | M | `02` | `confirm_plan` with steps refused until the profile was read in the turn; the profile goes to the block author as context |
