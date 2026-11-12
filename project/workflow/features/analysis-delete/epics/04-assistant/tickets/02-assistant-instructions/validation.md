# Validation 02 · The Assistant knows how to delete an analysis

Feature: `analysis-delete` · Epic: `04-assistant` · Ticket: `02-assistant-instructions`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, mcp http://localhost:5360, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200` and `curl -s http://localhost:3200/health` answers 200.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-delete` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

Each answer of the Assistant may take up to two minutes; wait for the composer to be ready again before judging a step.

## Preconditions

- A draft exists with its id in `ID`: `ID=$(curl -s -X POST http://localhost:5362/analyses -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"Delete test assistant","periodStart":"2026-07-01","periodEnd":"2026-09-30"}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")`
- The sample "Tests Pending at Discharge" is Published: `curl -s http://localhost:5362/analyses/tests-pending-at-discharge -H 'X-Organization-Id: northgate-health' | python3 -c "import json,sys; print(json.load(sys.stdin)['lifecycle'])"` prints `published`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `grep -rniE 'never deleted\|Saying an analysis is deleted' services/assistant/.agent \| wc -l` | `0` |
| 2 | Offline: `grep -c 'titration_preview_delete_analysis\|titration_delete_analysis' services/assistant/.agent/agents/assistant.md` | `2` or more |
| 3 | Offline: `pnpm --filter @titration/assistant test 2>&1 \| grep -E 'Tests +\|failed' \| tail -3` | A `Tests` line with `passed` and no `failed` |
| 4 | Open `http://localhost:5374/analyses/$ID` (the value of `ID`), open the Assistant with Ask, type `Delete this analysis.` and send | The Conversation shows a Plan with a confirmation (approve and reject controls). The Plan names "Delete test assistant" and says it cannot be undone |
| 5 | Before approving: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/analyses/$ID -H 'X-Organization-Id: northgate-health'` | `200` |
| 6 | Approve the Plan and wait for the answer | The Assistant's answer says the analysis was deleted and names "Delete test assistant"; the page now shows the Analyses library, not the analysis |
| 7 | `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/analyses/$ID -H 'X-Organization-Id: northgate-health'` | `404` |
| 8 | Open `http://localhost:5374/analyses/tests-pending-at-discharge`, start a new Conversation with Ask, type `Delete this analysis.` and send | The answer says a published analysis is deprecated first. The Conversation shows one Plan with two steps, the first about Deprecate and the second about Delete, and one confirmation |
| 9 | Reject the Plan, wait, then `curl -s http://localhost:5362/analyses/tests-pending-at-discharge -H 'X-Organization-Id: northgate-health' \| python3 -c "import json,sys; print(json.load(sys.stdin)['lifecycle'])"` | `published` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE http://localhost:5362/analyses/$ID -H 'X-Organization-Id: northgate-health'
```
