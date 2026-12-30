# Validation 03 · The Assistant names the analysis

Feature: `saved-analysis-origin-and-name` · Epic: `03-self-naming` · Ticket: `03-assistant-names`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5962/playbooks` prints `200`.

## Preconditions

- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/saved-analysis-origin-and-name` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.
- The Organization holds data (the orchestrator loaded the sample) and the Assistant answers (the orchestrator probed it).
- `sh` lines use: `T=http://localhost:5962; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'Content-Type: application/json')`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `pnpm --filter @titration/mcp test 2>&1 \| tail -5` | The run passes with no failure |
| 2 | Offline: `grep -rl 'titration_name_analysis' services/mcp/Titration services/assistant/.agent \| wc -l` | `3` or more |
| 3 | Open http://localhost:5974, start a new Conversation, type `How many patients are there by gender? Make it an analysis.` and send; wait until the answer ends (10 minutes at most). Note the header's title as `T1` | An analysis shows with a title |
| 4 | Type `Add a second part: patients by birth decade, as a chart.` and send; wait until the answer ends. Note the header's title as `T2` (reload the page once if the panel still shows `T1`) | The analysis is on version 2; `T2` is not empty |
| 5 | `sh` `curl -s "$T/analyses?conversationId=<the Conversation's id from the address bar>" "${H[@]}"`, take the one `id`, then `curl -s $T/analyses/<id> "${H[@]}"` and read `title` and `titleSetBy` | `title` equals `T2`; `titleSetBy` is `assistant` |
| 6 | Compare `T1` and `T2` | `T2` differs from `T1` and mentions what the second part added (decade, age or birth), in any wording |
| 7 | Check the browser console messages | No error-level message since step 3 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: in the Conversations list, select the Conversation of step 3 and delete it.

```sh
nothing
```
