# Epic 02 · The validator writes the OK

Feature: `assistant-reliability` · Status: see `state.json`

## Goal

The Assistant can no longer grade its own work. The page tools report, per block, exactly what the page shows: drawn, failed with the reasons, or not run. When the Assistant reports a Plan step as done, the service checks the last run of that block in the step: no ok run after the last write means the step is not done, and the Assistant reads why. The line under a done step is written by the service from the run ("Ran block 4 · chart drawn", "Ran block 3 · 77 rows"), never from the model's own words. The Assistant's instructions say so and carry no template sentence to copy.

## Why this is one testable unit

The entry point is the Conversation on an analysis. A person asks the Assistant to run a block whose chart cannot be drawn and reads the action line: it names the failure. They ask the Assistant to add a chart and approve the Plan: a step never shows as done with "chart drawn" while the block on screen shows a failure, and the lines of done steps are the tool's lines. The service's own tests prove the gate.

## Start

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/web test
pnpm --filter @titration/assistant test
cd apphost && aspire run -- --Assistant:Enabled=true
```

Open: `http://localhost:5174/analyses`. Ready when: `GET http://localhost:3000/health` and `GET http://localhost:5162/health` answer 200.

## Scenarios

### S1 · The action line tells the truth

- Given: the probe analysis of epic 01 (query `dup` with a repeated `a`, bar chart on it), open in the Editor
- When: the person opens the Assistant with Ask and writes "Run block 2"
- Then: the Conversation shows an action line `Ran block 2 · failed: Chart data cannot be drawn…` and the answer says the chart cannot be drawn and why, in plain words; no line says the chart was drawn.

### S2 · The step waits for an ok run

- Given: the same analysis
- When: the person writes "Fix block 1 so the categories do not repeat, then run block 2" and approves the Plan
- Then: every step shown as done carries a line that starts with `Ran block N · ` or `Wrote block N · ` as the tools return it; the step for block 2 shows done with `Ran block 2 · chart drawn` only once the chart draws on screen; if the Assistant could not make it draw, the step shows failed or asks, never done.

### S3 · The service refuses a false done

- Given: the worktree
- When: the person runs `pnpm --filter @titration/assistant test`
- Then: it is green and includes tests that a `plan_step` `done` on a block without an ok run in the step is refused with a sentence that names the block and the last failure, and that the line of a done step equals the run tool's line.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-page-tools-report-the-shown-verdict` | M | `01-chart-rules-in-run/02` | `run_block`, `run_analysis` and `read_analysis` answer per block what the page shows, chart draw verdict included, each with the line the page would write |
| `02-service-marks-the-step-done` | M | `01` | The service refuses `plan_step done` without an ok run of the block after its last write in the step, and writes the step line from that run |
| `03-assistant-prompt-without-template-lines` | S | `02` | The Assistant's instructions: done and the line come from the service; no sentence to copy; the "waits for data" exception removed |
