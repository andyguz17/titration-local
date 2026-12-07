# Validation 01 · The local stack shows HIE a folder of the checkout

Feature: `loads-through-hie` · Epic: `02-local-loads` · Ticket: `01-samples-folder`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, mcp http://localhost:5360, HFS http://localhost:5370, HIE http://localhost:5371.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5371/health` prints `200`.

## Preconditions

- Set `N=$(date +%s)` once and keep it for every step.
- Other validators deliver data and create views named `val_*` on this stack at the same time; ignore sources and views you did not create.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `mkdir -p /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/apphost/hie/samples/val-folder-$N && printf '%s\n' '{"resourceType":"Basic","id":"val-basic-'$N'","code":{"text":"val"}}' > /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/apphost/hie/samples/val-folder-$N/a.ndjson` | No error |
| 2 | `curl -s -H 'Content-Type: application/json' -d "{\"source\":{\"type\":\"folder\",\"path\":\"/samples/val-folder-$N\",\"pattern\":\"*.ndjson\"}}" http://localhost:5371/api/sources/test` | The body holds `"reachable":true` and `"objects":1` |
| 3 | `P=$(curl -s -X POST -H 'X-Organization-Id: northgate-health' -H "Idempotency-Key: $(uuidgen)" http://localhost:5362/transforms/passthrough/engine-file \| python3 -c 'import json,sys; print(json.load(sys.stdin)["path"])')` then `curl -s -o /dev/null -w '%{http_code}' -H 'Content-Type: application/json' -d "{\"id\":\"val-folder-$N\",\"name\":\"Val folder $N\",\"source\":{\"type\":\"folder\",\"path\":\"/samples/val-folder-$N\",\"pattern\":\"*.ndjson\"},\"format\":\"ndjson\",\"delivery\":{\"method\":\"rest\"},\"transform\":\"$P\"}" http://localhost:5371/api/sources` | `200` or `201` |
| 4 | `curl -s http://localhost:5371/api/sources/val-folder-$N` every 2 s, at most 60 s | `"sent":1` appears |
| 5 | `curl -s -o /dev/null -w '%{http_code}' -H 'X-Tenant-ID: northgate-health' http://localhost:5370/Basic/val-basic-$N` | `200` |
| 6 | `git -C /home/andres/Helios/titration/.claude/worktrees/loads-through-hie status --short -- apphost/hie/samples` | Prints nothing |
| 7 | `git -C /home/andres/Helios/titration/.claude/worktrees/loads-through-hie ls-files apphost/hie/samples \| wc -l` | `1` or more (the folder is in a fresh checkout) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
