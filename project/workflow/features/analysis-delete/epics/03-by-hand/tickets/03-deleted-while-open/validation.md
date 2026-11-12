# Validation 03 · An open analysis that the Assistant deletes lands on the library

Feature: `analysis-delete` · Epic: `03-by-hand` · Ticket: `03-deleted-while-open`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The landing itself is seen with the real Assistant in epic 04; here it is checked through the web's own tests and through the page that stays for a deleted address.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, mcp http://localhost:5360, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-delete` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Preconditions

- A draft exists with its id in `ID`: `ID=$(curl -s -X POST http://localhost:5362/analyses -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"Delete test open","periodStart":"2026-07-01","periodEnd":"2026-09-30"}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `pnpm --filter @titration/web exec vitest run -t "deleted by the Assistant" 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 2 | Offline: `pnpm --filter @titration/web test 2>&1 \| grep -E 'Tests +\|failed' \| tail -3` | A `Tests` line with `passed` and no `failed` |
| 3 | Open `http://localhost:5374/analyses/$ID` (the value of `ID`) | The analysis "Delete test open" opens |
| 4 | `curl -s -o /dev/null -w '%{http_code}' -X DELETE http://localhost:5362/analyses/$ID -H 'X-Organization-Id: northgate-health'`, then reload the page | The command prints `204`; the page shows "This analysis does not exist." and a link to Analyses |
| 5 | Follow the link to Analyses and type `Delete test open` in the search box | The library opens; no row is listed for that name |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
