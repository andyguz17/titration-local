# Validation 02 · Describe it ends saved and run

Feature: `analysis-one-shot` · Epic: `04-one-shot-describe` · Ticket: `02-describe-it-ends-saved-and-run`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS (`pnpm --filter @titration/fhir-load load ...` per its README if `select count(*) from v_pending_at_discharge` is 0) and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/assistant check
pnpm --filter @titration/assistant test
pnpm --filter @titration/web check
pnpm --filter @titration/web test
cd apphost && aspire run -- --Assistant:Enabled=true
```

Ready when: http://localhost:5174 answers 200, `GET http://localhost:3000/health` answers 200.

## Preconditions

- `curl -s -H "X-Organization-Id: northgate-health" "http://localhost:5162/analyses?folder=unsorted"` answers `{"items":[]}` (sample option off). If not, note the existing ids so the new analysis can be told apart.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5174/analyses/new; read the Describe it detail | The hint under "Draft the analysis" reads "Creates the analysis, builds and runs the blocks, and saves version 0.1 after you approve the plan" |
| 2 | Type "I want to understand which lab tests are still pending when patients are discharged: how often it happens, by service line and week, which tests are most often pending, and how long they take to come back" and click "Draft the analysis"; wait for the Plan card | The card has a name, at most 8 steps, and the last step reads "Save version 0.1 and run the analysis" |
| 3 | Click "Approve plan"; wait until the URL is an Editor (`/analyses/<id>`) and the Conversation shows the Plan finished (at most 8 minutes) | No question card appeared; every step line is done; the last step's line contains "Saved version 0.1" |
| 4 | Snapshot the block list | Every block row shows a data line (rows, "chart" or a run time); none reads "Not run yet" |
| 5 | Open the Document segment | At least two blocks with results are shown |
| 6 | Open History | One version, 0.1 |
| 7 | Open Runs | One finished run of kind analysis for version 0.1; the block runs made while building are listed too (Runs lists block runs since analysis-runs), all ok |
| 8 | Read the Assistant's last line | Matches "N blocks, M ran ok · K in the Document · version 0.1 saved · R runs" (order may vary); R is the total the Runs page shows, and the line may say how many of them are analysis runs |
| 9 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/<id>` and count blocks, blocks with non-null `result`, blocks with `inDocument` true; `curl .../analyses/<id>/runs` and `.../analyses/<id>/versions` | N, M, K and R equal step 8; exactly one run has kind analysis; versions 1 |
| 10 | For every query block in the analysis body, read `result.outputs[*].rowCount` (or the rows length) | Each below 5,000 |
| 11 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Leave the analysis for manual validation. Stop `aspire run`.
