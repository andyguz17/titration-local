# Validation 01 · Page tools report the shown verdict

Feature: `assistant-reliability` · Epic: `02-validator-writes-ok` · Ticket: `01-page-tools-report-the-shown-verdict`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker, the .NET 10 SDK and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/web check
pnpm --filter @titration/web test
cd apphost && aspire run -- --Assistant:Enabled=true
```

Ready when: `GET http://localhost:3000/health`, `GET http://localhost:5162/health` answer 200 and `http://localhost:5174/analyses` lists analyses.

## Preconditions

- An analysis "Chart rules probe" exists with block 1 a query `-- output: dup` returning two rows with the same `k` `a`, and block 2 a bar chart on `dup` (create it with steps 1 to 3 of validation `01-chart-rules-in-run/02` if absent). Its id is `A`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test 2>&1 \| grep -c -i "chart drawn\|could not be drawn\|shown"` | At least 3 |
| 2 | In the browser open `http://localhost:5174/analyses/A`, click `Run` in the head and wait for the run to end | Block 2 shows a failure notice whose text contains `Chart data cannot be drawn` |
| 3 | Click `Ask` in the head, type `Run block 2` in the composer and send; wait up to 90 s | The Conversation shows an action line that starts with `Ran block 2 · failed:` and contains `could not be drawn` or `cannot be drawn`; no line contains `chart drawn` |
| 4 | Select block 1 in the block list, click `Show code`, replace the code with `-- output: dup` and a new line `select 'a' as k, 1 as v union all select 'b' as k, 2 as v`, click `Run block`, wait, then select block 2 and click `Run block`, wait | Block 2 draws two bars |
| 5 | In the Conversation send `Run block 2`; wait up to 90 s | An action line `Ran block 2 · chart drawn` |
| 6 | In the Conversation send `Which blocks show a result right now?`; wait up to 90 s | The answer says block 1 and block 2 show a result (any wording) and names no failure |
| 7 | `pnpm --filter @titration/web test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run`. The probe analysis may stay; do not save a version.
