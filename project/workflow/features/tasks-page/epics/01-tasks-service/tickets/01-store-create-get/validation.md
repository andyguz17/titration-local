# Validation 01 · Store tasks, create one and read it

Feature: `tasks-page` · Epic: `01-tasks-service` · Ticket: `01-store-create-get`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- Run every step in one shell after: `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; J='Content-Type: application/json'`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ID=$($TS new "VAL0101 plain"); $TS field $ID "(d['line'], d['status'], d['assignedTo'], d['createdBy']['id'], d['reference'], d['done'], d['dueTomorrow'], [a['kind'] for a in d['activity']])"` | `('VAL0101 plain', 'open', {'id': 'maya', 'name': 'Maya Okafor'}, 'maya', None, None, False, ['created'])` |
| 2 | `curl -s -w ' %{http_code}' -X POST $T/tasks -H "$O" -H "$J" -H "Idempotency-Key: $(uuidgen)" -d '{"line":"VAL0101 with ref","details":"d","dueOn":null,"origin":{"kind":"ask-bar","page":"Reports"},"reference":{"kind":"page","label":"Reports","href":"/reports","id":null,"version":"1.2"}}' \| tee /tmp/val0101.json \| tail -c 4` | ` 201` |
| 3 | `ID2=$(python3 -c "import json;print(json.loads(open('/tmp/val0101.json').read()[:-4])['id'])"); $TS field $ID2 "(d['origin'], d['reference'], d['details'])"` | `({'kind': 'ask-bar', 'page': 'Reports'}, {'kind': 'page', 'label': 'Reports', 'href': '/reports', 'id': None, 'version': '1.2'}, 'd')` |
| 4 | `ID3=$($TS new "VAL0101 due" $($TS tomorrow)); ID4=$($TS new "VAL0101 today" $($TS today)); $TS field $ID3 "d['dueTomorrow']"; $TS field $ID4 "d['dueTomorrow']"` | `True` then `False` |
| 5 | `curl -s -w ' %{http_code}' -X POST $T/tasks -H "$O" -H "$J" -H "Idempotency-Key: $(uuidgen)" -d '{"line":"   ","details":null,"dueOn":null,"origin":{"kind":"by-hand","page":null},"reference":null}'` | Ends with ` 400` and the body contains `"code":"task-line-required"` |
| 6 | `L=$(python3 -c "print('x'*201)"); curl -s -w ' %{http_code}' -X POST $T/tasks -H "$O" -H "$J" -H "Idempotency-Key: $(uuidgen)" -d "{\"line\":\"$L\",\"details\":null,\"dueOn\":null,\"origin\":{\"kind\":\"by-hand\",\"page\":null},\"reference\":null}"` | Ends with ` 400` and the body contains `"code":"task-line-too-long"` |
| 7 | `curl -s -w ' %{http_code}' -X POST $T/tasks -H "$O" -H "$J" -H "Idempotency-Key: $(uuidgen)" -d '{"line":"VAL0101 bad","details":null,"dueOn":"tomorrow","origin":{"kind":"by-hand","page":null},"reference":null}'` | Ends with ` 400` and the body contains `"code":"task-invalid"` |
| 8 | `curl -s -w ' %{http_code}' -X POST $T/tasks -H "$O" -H "$J" -H "Idempotency-Key: $(uuidgen)" -d '{"line":"VAL0101 bad","details":null,"dueOn":null,"origin":{"kind":"by-hand","page":null},"reference":{"kind":"page","label":"Reports","href":"https://example.org","id":null,"version":null}}'` | Ends with ` 400` and the body contains `"code":"task-invalid"` |
| 9 | `curl -s -w ' %{http_code}' -X POST $T/tasks -H "$O" -H "$J" -d '{"line":"VAL0101 nokey","details":null,"dueOn":null,"origin":{"kind":"by-hand","page":null},"reference":null}'` | Ends with ` 400` and the body contains `"code":"idempotency-key-required"` |
| 10 | `K=$(uuidgen); B='{"line":"VAL0101 twice","details":null,"dueOn":null,"origin":{"kind":"by-hand","page":null},"reference":null}'; A1=$(curl -s -X POST $T/tasks -H "$O" -H "$J" -H "Idempotency-Key: $K" -d "$B" \| python3 -c "import json,sys;print(json.load(sys.stdin)['id'])"); A2=$(curl -s -X POST $T/tasks -H "$O" -H "$J" -H "Idempotency-Key: $K" -d "$B" \| python3 -c "import json,sys;print(json.load(sys.stdin)['id'])"); [ "$A1" = "$A2" ] && echo same` | `same` |
| 11 | `curl -s -w ' %{http_code}' $T/tasks/no-such-task -H "$O"` | Ends with ` 404` and the body contains `"code":"task-not-found"` |
| 12 | `curl -s -w ' %{http_code}' $T/tasks/$ID -H 'X-Organization-Id: other-org'` | Ends with ` 404` and the body contains `"code":"task-not-found"` |
| 13 | `curl -s -X POST $T/tasks -H "$O" -H "$J" -H 'X-User-Id: daniel' -H "Idempotency-Key: $(uuidgen)" -d '{"line":"VAL0101 daniel","details":null,"dueOn":null,"origin":{"kind":"by-hand","page":null},"reference":null}' \| python3 -c "import json,sys;d=json.load(sys.stdin);print(d['assignedTo'], d['createdBy']['id'])"` | `{'id': 'daniel', 'name': 'daniel'} daniel` |
| 14 | `curl -s $T/openapi/v1.json \| python3 -c "import sys;t=sys.stdin.read();print('CreateTask' in t, 'GetTask' in t)"` | `True True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0101
ID5=$(curl -s -G http://localhost:5362/tasks --data-urlencode "q=VAL0101" -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: daniel' | python3 -c "import json,sys;print(' '.join(t['id'] for t in json.load(sys.stdin)['items']))"); for i in $ID5; do curl -s -o /dev/null -X PUT http://localhost:5362/tasks/$i/status -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: daniel' -H 'Content-Type: application/json' -d '{"status":"done"}'; done
rm -f /tmp/val0101.json
```
