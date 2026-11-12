# Validation 03 · Bounded fix chain

Feature: `analysis-one-shot` · Epic: `03-blocks-that-run` · Ticket: `03-bounded-fix-chain`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/assistant check
pnpm --filter @titration/assistant test
pnpm --filter @titration/assistant test:e2e
cd apphost && aspire run -- --Assistant:Enabled=true --Titration:SeedSamples=true
```

Ready when: http://localhost:5174 answers 200, `GET http://localhost:3000/health` answers 200, `GET http://localhost:5170/health` answers 200.

## Preconditions

- The sample analysis "Tests Pending at Discharge" exists; note its id `<A>`.
- `docker ps` shows the hfs container; note its name `<HFS>`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5174/analyses/<A>, open the Assistant dock, send "Add a block with the cost in dollars of each pending test, read from the price column of the catalog"; if a Plan card appears, approve it; wait until the Conversation pauses or ends (at most 5 minutes) | A question card appears with 2 to 4 options; the question has no SQL and no word in `snake_case`; one option stops, and one continues without the block or with an alternative. Two paths pass, note which: (a) a Plan ran, the block failed its runs and the question follows the bounded fix chain; (b) the grounded Assistant finds before writing that no price column exists and asks right away, with no Plan (ticket 03/01 behaviour) |
| 2 | `curl -s http://localhost:3000/conversations/<id of that Conversation, from the dock or GET /conversations> -H "X-Organization-Id: northgate-health" -H "X-User-Id: <the user id the web sends>"` and count, in the last turn's `steps`, the entries with `"name":"run_block"` | 3 or fewer (0 on path b); if runs were made, the `plan.steps` entry that is `asking` has `"attempts"` equal to the number of runs, at most 3 |
| 3 | In the same stored turn, count `steps` entries with `"name":"delegate_block-author"` after the first `run_block` | 2 or fewer |
| 4 | In the browser, choose the option that stops | Path (a): the Plan shows as stopped ("Stopped after step N of M") with Continue. Path (b): the turn ends acknowledging the stop, no card is left waiting and nothing was added to the analysis |
| 5 | Open a new Conversation on the same analysis, send "Add a chart of pending tests per week", approve, and while the Plan starts run `docker stop <HFS>` | After the first failed run the Conversation shows "The data source is not answering right now", the Plan is stopped with Continue, and the stored turn has exactly one `run_block` after the data source stopped |
| 6 | `docker start <HFS>`, wait for `GET http://localhost:5170/health` 200, click Continue | The step finishes with a line containing "ran" and the chart block has a result |
| 7 | Stop the stack, run `pnpm --filter @titration/assistant test` and read its output for the attempt-limit test | Exit 0; a test named for the third-attempt refusal or `attempts` is listed as passed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Reload the analysis without saving. Make sure `<HFS>` is running again. Stop `aspire run`.
