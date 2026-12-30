# Validation 01 · Seen is retired from the server and the contract

Feature: `analysis-new-mark` · Epic: `02-seen-leaves-the-server` · Ticket: `01-retire-seen`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5762/health` prints `200`.

## Preconditions

- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-new-mark` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `pnpm --filter @titration/titration test 2>&1 \| tail -5` | Every test passed, none failed |
| 2 | Offline: `pnpm --filter @titration/mcp test 2>&1 \| tail -5` | Every test passed, none failed |
| 3 | Offline: `grep -c -i 'seen' services/titration/openapi/titration.json; grep -c -i 'differs.*seen\|markBlockSeen' apps/web/src/services/titration/openapi.gen.ts` | `0` and `0` |
| 4 | Offline: `grep -c 'differs' services/titration/openapi/titration.json` | 1 or more |
| 5 | Open http://localhost:5774, start a new Conversation, type `How many laboratory reports are there by status, and how did that change by month?` and send; wait until the answer ends (10 minutes at most). Then send `Add a table of the ten most common tests at the end` and wait until the answer ends. Read the analysis id from the page address or from the network request to `/analyses/<id>` | An id is read; the line under the header shows Version 2 |
| 6 | `curl -s -o /dev/null -w '%{http_code}' -X PUT http://localhost:5762/analyses/<id>/versions/2/differs/abc/seen` with the headers the web sends on its requests to titration | `404` or `405` |
| 7 | Read the body of the web's own `GET /analyses/<id>` request (network panel) | It has `differs` with at least one block carrying `fingerprint` and `line`; the text `seen` appears nowhere in the body |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
