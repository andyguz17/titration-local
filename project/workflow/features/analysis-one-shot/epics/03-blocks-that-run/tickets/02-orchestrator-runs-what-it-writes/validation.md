# Validation 02 · Orchestrator runs what it writes

Feature: `analysis-one-shot` · Epic: `03-blocks-that-run` · Ticket: `02-orchestrator-runs-what-it-writes`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/assistant check
pnpm --filter @titration/assistant test
cd apphost && aspire run -- --Assistant:Enabled=true --Titration:SeedSamples=true
```

Ready when: http://localhost:5174 answers 200, `GET http://localhost:3000/health` answers 200.

## Preconditions

- The sample analysis "Tests Pending at Discharge" exists (folder "Pending at discharge"). Note its id `<A>`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "template" services/assistant/.agent/agents/assistant.md` | 0 or 1 |
| 2 | `grep -c -i "run_block" services/assistant/.agent/agents/assistant.md` | At least 2 |
| 3 | Open http://localhost:5174/analyses/<A> in the browser, open the Assistant dock, type "Add a chart of pending tests per week" and send | A Plan card appears with "Approve plan" |
| 4 | Click "Approve plan" and wait until the Conversation shows the Plan finished (at most 3 minutes) | The step lines contain "ran" and a number of rows or "chart"; no line reads only "Wrote block N · unsaved" |
| 5 | Snapshot the block list | A new chart block exists; its row shows a data line (rows or a run time), not "Not run yet" |
| 6 | Click the new block | The detail shows a drawn chart, not "This block has no result" |
| 7 | Read the last line of the Assistant's answer | It matches "N blocks, M ran ok · K in the Document" |
| 8 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/<A>` and count the blocks, those with a non-null `result`, and those with `inDocument` true | The three numbers equal N, M and K from step 7 |
| 9 | Read the analysis head | Unsaved changes are indicated and "Save version" is offered; History did not gain a version |
| 10 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Discard the unsaved change (reload the page without saving). Stop `aspire run`.
