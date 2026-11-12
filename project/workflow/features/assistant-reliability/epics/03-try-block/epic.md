# Epic 03 · Try block

Feature: `assistant-reliability` · Status: see `state.json`

## Goal

The block author tests every block it writes, of any type, before the Assistant puts it on the page. A try executes one block's code against the outputs of the analysis's latest run, exactly as a run would, and answers the result or the failure with its reasons, but records nothing: no run row, nothing in Runs, nothing on the page. The author gets at most five tries per task. The person sees the Assistant working as before, and Runs no longer fills with the author's attempts.

## Why this is one testable unit

The entry points are the new endpoint, the MCP tool and the Conversation. A person tries a block with curl and sees the result and no new run. They ask the Assistant for a chart and see Runs grow only by the runs the Plan makes on the page, while the service log shows the author's tries.

## Start

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/titration test
pnpm --filter @titration/mcp test
pnpm --filter @titration/assistant test
cd apphost && aspire run -- --Assistant:Enabled=true
```

Open: `http://localhost:5174/analyses`. Ready when: `GET http://localhost:5162/health`, `GET http://localhost:5160/health` and `GET http://localhost:3000/health` answer 200.

## Scenarios

### S1 · A try answers without a run

- Given: an analysis with one query block that ran ok
- When: the person sends `POST /analyses/{id}/blocks/try` with a query `select 1 as one`
- Then: 200 with `status` `ok`, one row and the column `one`; `GET /analyses/{id}/runs` lists the same number of runs as before; the Editor shows no change.

### S2 · A try of a chart that cannot draw says why

- Given: the same analysis, whose latest run has an output `dup` with a repeated `a`
- When: the person tries a bar chart on `dup`
- Then: 200 with `status` `failed` and `reason` starting `Chart data cannot be drawn` and naming the repeated id; still no new run.

### S3 · The author tries before the page runs

- Given: the Editor of an analysis with a query block that ran, the Assistant open
- When: the person asks "Add a bar chart of block 1" and approves the Plan
- Then: Runs grows by exactly the runs the Plan makes on the page (the block's run and the final run when there is one); the service log has `assistant.tool_call` lines naming `titration_try_block` from agent `block-author` before the page run; the chart draws.

### S4 · Five tries at most

- Given: the worktree
- When: the person runs `pnpm --filter @titration/assistant test`
- Then: it is green and includes a test that the sixth `titration_try_block` of one block-author task is refused with a sentence that tells the author to return its best code.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-try-endpoint` | L | `01-chart-rules-in-run/02` | `POST /analyses/{id}/blocks/try` executes one block of any type against the latest run's outputs and persists nothing |
| `02-try-tool-in-mcp` | S | `01` | `titration_try_block` in the MCP |
| `03-block-author-tries-before-returning` | M | `02` | The block author tries every block before returning; the service refuses a sixth try per task |
