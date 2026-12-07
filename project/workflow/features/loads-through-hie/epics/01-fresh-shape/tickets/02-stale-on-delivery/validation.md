# Validation 02 · A kept data shape goes stale when HIE delivers

Feature: `loads-through-hie` · Epic: `01-fresh-shape` · Ticket: `02-stale-on-delivery`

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
- Set `N=$(date +%s)` once and keep it for every step.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape` twice; note the `count` of the item `Device` as D0 (0 when there is no such item) | Both answers are `200` JSON with `items` |
| 2 | `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape/Device` | `404` when D0 is 0, otherwise `200` |
| 3 | Delivery recipe with `KIND=devices`, `FILE=a.ndjson` and `LINES` = three lines `{"resourceType":"Device","id":"val-dev-$N-1","status":"active"}` with ids ending `-1`, `-2`, `-3`; wait until delivered (sent 3) | The source reports `"sent":3` |
| 4 | Right after, once: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape` | The item `Device` has `count` D0 + 3 |
| 5 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape/Device` | `"count"` is D0 + 3 and `elements` lists the path `status` |
| 6 | `curl -s -w ' %{time_total}' -o /dev/null -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape` three times in a row | Each answers in under 5 seconds |
| 7 | `curl -s http://localhost:5362/openapi/v1.json \| grep -c GetDataShape` | A number above 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
