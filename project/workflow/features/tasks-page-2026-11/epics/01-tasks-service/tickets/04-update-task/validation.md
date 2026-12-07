# Validation 04 · Update a task

Feature: `tasks-page` · Epic: `01-tasks-service` · Ticket: `04-update-task`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- Run every step in one shell after: `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; J='Content-Type: application/json'; put() { curl -s -o /dev/null -w '%{http_code}\n' -X PUT $T/tasks/$1 -H "$O" -H "$J" -d "$2"; }; last() { $TS field $1 "[a['text'] for a in d['activity'] if a['kind']=='edited']"; }`.
- A task exists: `ID=$($TS new "VAL0104 first")`; `TM=$($TS tomorrow)`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `put $ID '{"line":"VAL0104 second","details":null,"dueOn":null,"reference":null}'; $TS field $ID "d['line']"; last $ID` | `200`, `VAL0104 second`, `['changed the line']` |
| 2 | `put $ID "{\"line\":\"VAL0104 second\",\"details\":\"more\",\"dueOn\":\"$TM\",\"reference\":null}"; $TS field $ID "(d['details'], d['dueTomorrow'])"; last $ID` | `200`, `('more', True)`, `['changed the line', 'changed the details', 'changed the date']` |
| 3 | `put $ID "{\"line\":\"VAL0104 second\",\"details\":\"more\",\"dueOn\":\"$TM\",\"reference\":{\"kind\":\"page\",\"label\":\"Reports\",\"href\":\"/reports\",\"id\":null,\"version\":null}}"; last $ID \| tr ',' '\n' \| tail -1` | `200`, then a line containing `pointed it at Reports` |
| 4 | `put $ID "{\"line\":\"VAL0104 second\",\"details\":\"more\",\"dueOn\":\"$TM\",\"reference\":{\"kind\":\"page\",\"label\":\"Home\",\"href\":\"/\",\"id\":null,\"version\":null}}"; last $ID \| tr ',' '\n' \| tail -1; $TS field $ID "d['reference']['label']"` | `200`, a line containing `pointed it at Home`, then `Home` |
| 5 | `put $ID "{\"line\":\"VAL0104 second\",\"details\":\"more\",\"dueOn\":\"$TM\",\"reference\":{\"kind\":\"page\",\"label\":\"Home\",\"href\":\"/\",\"id\":null,\"version\":null}}"; $TS field $ID "len([a for a in d['activity'] if a['kind']=='edited'])"` | `200`, then `5` |
| 6 | `put $ID "{\"line\":\"VAL0104 second\",\"details\":\"more\",\"dueOn\":\"$TM\",\"reference\":null}"; last $ID \| tr ',' '\n' \| tail -1; $TS field $ID "d['reference']"` | `200`, a line containing `pointed it at nothing`, then `None` |
| 7 | `put $ID '{"line":"  ","details":null,"dueOn":null,"reference":null}'; put $ID '{"line":"VAL0104 x","details":null,"dueOn":"soon","reference":null}'; $TS field $ID "(d['line'], d['details'])"` | `400`, `400`, then `('VAL0104 second', 'more')` |
| 8 | `curl -s -X PUT $T/tasks/$ID -H "$O" -H "$J" -d '{"line":"  ","details":null,"dueOn":null,"reference":null}'` | The body contains `"code":"task-line-required"` |
| 9 | `put no-such-task '{"line":"VAL0104 x","details":null,"dueOn":null,"reference":null}'; curl -s -o /dev/null -w '%{http_code}\n' -X PUT $T/tasks/$ID -H 'X-Organization-Id: other-org' -H "$J" -d '{"line":"VAL0104 x","details":null,"dueOn":null,"reference":null}'` | `404`, `404` |
| 10 | `$TS status $ID done; put $ID "{\"line\":\"VAL0104 third\",\"details\":\"more\",\"dueOn\":\"$TM\",\"reference\":null}"; $TS field $ID "(d['status'], d['done'] is not None, d['line'])"` | `200`, `200`, then `('done', True, 'VAL0104 third')` |
| 11 | `curl -s $T/openapi/v1.json \| python3 -c "import sys;print('UpdateTask' in sys.stdin.read())"` | `True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0104
```
