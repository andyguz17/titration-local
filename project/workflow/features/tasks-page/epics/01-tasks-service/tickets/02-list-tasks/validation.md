# Validation 02 · List tasks with status, search and counts

Feature: `tasks-page` · Epic: `01-tasks-service` · Ticket: `02-list-tasks`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- Run every step in one shell after: `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'`.
- The baseline is read: `read O0 P0 D0 T0 M0 <<< "$($TS counts)"` (open, in progress, done, to do, due tomorrow).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `A=$($TS new "VAL0102 Alpha undated"); read O1 P1 D1 T1 M1 <<< "$($TS counts)"; echo $((O1-O0)) $((T1-T0)) $((D1-D0)); $TS ids open VAL0102 \| grep -c $A; $TS ids done VAL0102 \| grep -c $A` | `1 1 0`, then `1`, then `0` |
| 2 | `B=$($TS new "VAL0102 Beta dated" $($TS tomorrow) '{"kind":"page","label":"Zebra0102 Reports","href":"/reports","id":null,"version":null}'); read O2 P2 D2 T2 M2 <<< "$($TS counts)"; echo $((M2-M0))` | `1` |
| 3 | `$TS ids open "zebra0102"` | Exactly the id in `$B` (compare with `echo $B`) |
| 4 | `$TS ids open "val0102 ALPHA"` | Exactly the id in `$A` |
| 5 | `curl -s -G $T/tasks --data-urlencode "q=no-such-text-0102" -H "$O" \| python3 -c "import json,sys;d=json.load(sys.stdin);print(len(d['items']), d['toDo'])"; echo $T2` | `0` followed by the same number the `echo` prints |
| 6 | `$TS ids open VAL0102` | The id in `$B` first, then the id in `$A` |
| 7 | `curl -s -G $T/tasks --data-urlencode "q=VAL0102" -H "$O" \| python3 -c "import json,sys;print(all('activity' not in t for t in json.load(sys.stdin)['items']))"` | `True` |
| 8 | `curl -s -o /dev/null -X POST $T/tasks -H "$O" -H 'Content-Type: application/json' -H 'X-User-Id: daniel' -H "Idempotency-Key: $(uuidgen)" -d '{"line":"VAL0102 daniel","details":null,"dueOn":null,"origin":{"kind":"by-hand","page":null},"reference":null}'; read O3 P3 D3 T3 M3 <<< "$($TS counts)"; echo $((T3-T2)); $TS ids open "VAL0102 daniel" \| wc -w` | `0`, then `0` |
| 9 | `curl -s -G $T/tasks --data-urlencode "q=VAL0102" -H 'X-Organization-Id: other-org' \| python3 -c "import json,sys;print(len(json.load(sys.stdin)['items']))"` | `0` |
| 10 | `$TS status $B done; read O4 P4 D4 T4 M4 <<< "$($TS counts)"; echo $((M4-M0)) $((D4-D0)); $TS ids done VAL0102 \| grep -c $B` | `200`, then `0 1`, then `1` |
| 11 | `curl -s -w ' %{http_code}' "$T/tasks?status=later" -H "$O"` | Ends with ` 400` and the body contains `"code":"task-invalid"` |
| 12 | `curl -s $T/openapi/v1.json \| python3 -c "import sys;print('ListTasks' in sys.stdin.read())"` | `True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0102
for i in $(curl -s -G http://localhost:5362/tasks --data-urlencode "q=VAL0102" -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: daniel' | python3 -c "import json,sys;print(' '.join(t['id'] for t in json.load(sys.stdin)['items']))"); do curl -s -o /dev/null -X PUT http://localhost:5362/tasks/$i/status -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: daniel' -H 'Content-Type: application/json' -d '{"status":"done"}'; done
```
