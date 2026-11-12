# Validation 05 · Search things a task can point at

Feature: `tasks-page` · Epic: `01-tasks-service` · Ticket: `05-search-references`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- Run every step in one shell after: `T=http://localhost:5362; O='X-Organization-Id: northgate-health'; refs() { curl -s -G $T/tasks/references --data-urlencode "q=$1" -H "${2:-$O}"; }`.
- An analysis named "VAL0105 Quokka readmissions" exists and its id is in `AID`: `AID=$(curl -s -X POST $T/analyses -H "$O" -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"VAL0105 Quokka readmissions","periodStart":"2026-07-01","periodEnd":"2026-09-30"}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `refs "quOKKa read" \| python3 -c "import json,sys;print([(i['kind'], i['label']) for i in json.load(sys.stdin)['items']])"` | `[('analysis', 'VAL0105 Quokka readmissions')]` |
| 2 | `refs "quokka" \| python3 -c "import json,sys;print(json.load(sys.stdin)['items'][0]['id'])"; echo $AID` | The same id twice |
| 3 | `refs "" \| python3 -c "import json,sys;print(json.load(sys.stdin))"; curl -s -w ' %{http_code}' $T/tasks/references -H "$O"` | `{'items': []}`, then a line ending with ` 200` that does not contain `task-not-found` |
| 4 | `refs "no-such-thing-0105" \| python3 -c "import json,sys;print(json.load(sys.stdin))"` | `{'items': []}` |
| 5 | `refs "quokka" 'X-Organization-Id: other-org' \| python3 -c "import json,sys;print(json.load(sys.stdin))"` | `{'items': []}` |
| 6 | In the browser open `http://localhost:5374/transforms` and read the name of the first transform in the list. If the list is empty, skip this step. Otherwise run `refs "<that name>" \| python3 -c "import json,sys;print([(i['kind'], i['label']) for i in json.load(sys.stdin)['items'] if i['kind']=='transform'])"` | A list that contains `('transform', '<that name>')` |
| 7 | In the browser open `http://localhost:5374/sources` and read the name of the first source in the list. If the list is empty, skip this step. Otherwise run `refs "<that name>" \| python3 -c "import json,sys;print([(i['kind'], i['label']) for i in json.load(sys.stdin)['items'] if i['kind']=='source'])"` | A list that contains `('source', '<that name>')` |
| 8 | `refs "a" \| python3 -c "import json,sys;k=[i['kind'] for i in json.load(sys.stdin)['items']];o={'analysis':0,'transform':1,'source':2};print(k==sorted(k,key=o.get))"` | `True` |
| 9 | `curl -s $T/openapi/v1.json \| python3 -c "import sys;print('SearchTaskReferences' in sys.stdin.read())"` | `True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE http://localhost:5362/analyses/$AID -H 'X-Organization-Id: northgate-health'
```
