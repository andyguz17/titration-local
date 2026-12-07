# Validation 01 · The reference of a task keeps a quote and a section

Feature: `tasks-page` · Epic: `01-task-passage` · Ticket: `01-reference-passage`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, catalog http://localhost:6206.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- Run every command in one shell after: `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; J='Content-Type: application/json'`.
- `REF='{"kind":"report","label":"VAL0101 Briefing","href":"/reports","id":null,"version":"1.0.0","quote":"  Oncology (24.8%) has the highest share.  ","section":"Findings"}'`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ID=$($TS new "VAL0101 with passage" "" "$REF"); $TS field $ID "(d['reference']['quote'], d['reference']['section'], d['reference']['version'])"` | `('Oncology (24.8%) has the highest share.', 'Findings', '1.0.0')` |
| 2 | `ID2=$($TS new "VAL0101 plain ref" "" '{"kind":"page","label":"Reports","href":"/reports","id":null,"version":null}'); $TS field $ID2 "(d['reference']['quote'], d['reference']['section'])"` | `(None, None)` |
| 3 | `ID3=$($TS new "VAL0101 blank" "" '{"kind":"page","label":"Reports","href":"/reports","id":null,"version":null,"quote":"   ","section":""}'); $TS field $ID3 "(d['reference']['quote'], d['reference']['section'])"` | `(None, None)` |
| 4 | `Q=$(python3 -c "print('x'*501)"); curl -s -w ' %{http_code}' -X POST $T/tasks -H "$O" -H "$J" -H "Idempotency-Key: $(uuidgen)" -d "{\"line\":\"VAL0101 long\",\"details\":null,\"dueOn\":null,\"origin\":{\"kind\":\"by-hand\",\"page\":null},\"reference\":{\"kind\":\"report\",\"label\":\"R\",\"href\":\"/reports\",\"id\":null,\"version\":null,\"quote\":\"$Q\",\"section\":null}}"` | Ends with ` 400` and the body contains `"code":"task-invalid"` |
| 5 | The same request with `"quote":null` and `"section":"<201 times the letter x>"` | Ends with ` 400` and the body contains `"code":"task-invalid"` |
| 6 | `curl -s -o /dev/null -w '%{http_code}' -X PUT $T/tasks/$ID -H "$O" -H "$J" -d '{"line":"VAL0101 with passage","details":null,"dueOn":null,"reference":{"kind":"report","label":"VAL0101 Briefing","href":"/reports","id":null,"version":"1.0.0"}}'; $TS field $ID "(d['reference']['label'], d['reference']['quote'], d['reference']['section'])"` | `200` then `('VAL0101 Briefing', None, None)` |
| 7 | `curl -s -o /dev/null -w '%{http_code}' -X PUT $T/tasks/$ID2 -H "$O" -H "$J" -d '{"line":"VAL0101 plain ref","details":null,"dueOn":null,"reference":{"kind":"analysis","label":"VAL0101 Analysis","href":"/analyses","id":null,"version":null,"quote":"24.8%","section":"By department"}}'; $TS field $ID2 "(d['reference']['quote'], d['reference']['section'])"` | `200` then `('24.8%', 'By department')` |
| 8 | `curl -s $T/openapi/v1.json \| python3 -c "import json,sys;d=json.load(sys.stdin);p=[s for n,s in d['components']['schemas'].items() if 'Reference' in n and 'quote' in s.get('properties',{})];print(len(p)>=1, all('section' in s['properties'] for s in p))"` | `True True` |
| 9 | `curl -s -o /dev/null -w '%{http_code}' $T/tasks/$ID -H 'X-Organization-Id: other-org'` | `404` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0101
```
