# Validation 01 · Editor, Document and run detail draw every kind

Feature: `analysis-chart-kinds` · Epic: `05-editor-draws-and-selects` · Ticket: `01-editor-document-run`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, Storybook http://localhost:6106.
```

Ready when: `GET http://localhost:5274` answers 200.

## Preconditions

- "Chart kinds sample" has a finished run: `curl -s http://localhost:5262/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` gives its id A; `curl -s -X POST http://localhost:5262/analyses/A/runs -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -H "Idempotency-Key: <unique>" -d '{}'` gives the run id R; read `http://localhost:5262/analyses/A/runs/R` every 2 s until `status` is neither `queued` nor `running` (at most 180 s). No block may be `failed`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Navigate to `http://localhost:5274/analyses/A/editor` at a 1280 px wide window; wait up to 30 s for the text `Weekly pending rate against limits`; scroll to the end of the page and back; then `browser_evaluate` `() => ({n:[...document.querySelectorAll('svg')].filter(s=>s.getBoundingClientRect().width>300).length, max:Math.max(0,...[...document.querySelectorAll('svg')].map(s=>s.getBoundingClientRect().width)), vw:innerWidth, bad:document.body.innerText.includes('could not be drawn')})` | `n` is 7 or more; `bad` is false |
| 2 | In the page snapshot, look for the block titles `Stays by week`, `Stay length against age`, `Stay length distribution`, `Stay length by unit`, `Admissions by weekday and hour`, `Discharge steps`, `Weekly pending rate against limits` | All seven titles are present |
| 3 | Navigate to `http://localhost:5274/analyses/A/document`; wait up to 30 s; scroll to the end; then the same `browser_evaluate` | `n` is 7 or more; `bad` is false |
| 4 | Navigate to `http://localhost:5274/analyses/A/runs/R`; click the output for `Stay length by unit` (a button or row whose name contains `stay-length-by-unit` or `Stay length by unit`); wait up to 15 s; then the same `browser_evaluate` | `n` is 1 or more; `bad` is false |
| 5 | Resize the window to 390 px wide, navigate to `http://localhost:5274/analyses/A/editor`, wait up to 30 s for `Stays by week`, then the same `browser_evaluate` | `max` is not greater than `vw`; `bad` is false |
| 6 | In a shell in `/home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds`: `pnpm --filter @titration/web check; echo exit=$?` and `pnpm --filter @titration/web test; echo exit=$?` | Both end with `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
