# Validation 03 · The views profile is profiled again when HIE delivers

Feature: `loads-through-hie` · Epic: `01-fresh-shape` · Ticket: `03-profile-restarts`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, mcp http://localhost:5360, HFS http://localhost:5370, HIE http://localhost:5371.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5371/health` prints `200`.

## Preconditions

- Delivery recipe (used by the steps; `KIND`, `FILE` and `LINES` are given by the step). It delivers resources through an HIE folder source of your own; the folder `/home/andres/Helios/titration/.claude/worktrees/loads-through-hie/apphost/hie/samples` is what HIE sees as `/samples`:

  ```sh
  N=${N:-$(date +%s)}
  mkdir -p /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/apphost/hie/samples/val-$KIND-$N
  printf '%s\n' "$LINES" > /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/apphost/hie/samples/val-$KIND-$N/$FILE
  P=$(curl -s -X POST -H 'X-Organization-Id: northgate-health' -H "Idempotency-Key: $(uuidgen)" http://localhost:5362/transforms/passthrough/engine-file | python3 -c 'import json,sys; print(json.load(sys.stdin)["path"])')
  curl -s -o /dev/null -w '%{http_code}\n' -H 'Content-Type: application/json' -d "{\"id\":\"val-$KIND-$N\",\"name\":\"Val $KIND $N\",\"source\":{\"type\":\"folder\",\"path\":\"/samples/val-$KIND-$N\",\"pattern\":\"*.ndjson\"},\"format\":\"ndjson\",\"delivery\":{\"method\":\"rest\"},\"transform\":\"$P\"}" http://localhost:5371/api/sources
  ```

  The last command prints `200` or `201` the first time and `409` when the source already exists (a second file in the same folder needs no new source). "Delivered" means `curl -s http://localhost:5371/api/sources/val-$KIND-$N` shows `"sent"` equal to the number of lines written so far; poll every 2 s, at most 60 s.
- Other validators deliver data and create views named `val_*` on this stack at the same time; use only the ids that carry your own `N`.
- Set `N=$(date +%s)` once and keep it for every step. `ROWS` below means: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views/profile \| python3 -c 'import json,sys; print([v["rows"] for v in json.load(sys.stdin)["items"] if v["name"]=="val_locations_'$N'"])'`.
- `HFSCOUNT` means the `total` of `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/Location?_summary=count'`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Delivery recipe with `KIND=locations`, `FILE=a.ndjson` and `LINES` = two lines `{"resourceType":"Location","id":"val-loc-$N-1","status":"active","name":"Val $N 1"}` with ids ending `-1`, `-2`; wait until delivered (sent 2). Note HFSCOUNT as C1 | The source reports `"sent":2`; C1 is 2 or more |
| 2 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d "{\"definition\":{\"resourceType\":\"ViewDefinition\",\"name\":\"val_locations_$N\",\"resource\":\"Location\",\"status\":\"active\",\"select\":[{\"column\":[{\"name\":\"id\",\"path\":\"id\",\"description\":\"The location id\"},{\"name\":\"name\",\"path\":\"name\",\"description\":\"The location name\"}]}]}}" http://localhost:5362/analyses/views` | Last line `201` |
| 3 | ROWS every 5 s, at most 90 s, until it prints one number | It prints `[C1]` |
| 4 | Delivery recipe again with the same `N` and `KIND`, `FILE=b.ndjson` and `LINES` = three lines with ids ending `-3`, `-4`, `-5`; wait until the source reports sent 5 | The source reports `"sent":5`; HFSCOUNT is C1 + 3 |
| 5 | ROWS once, right away | It prints one number (the kept profile or the new one); the request answers in under 5 seconds |
| 6 | ROWS every 5 s, at most 90 s | It prints `[C1 + 3]` within the 90 s |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
