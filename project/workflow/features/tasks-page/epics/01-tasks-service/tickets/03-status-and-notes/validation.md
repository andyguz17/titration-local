# Validation 03 · Set a task's status and add a note

Feature: `tasks-page` · Epic: `01-tasks-service` · Ticket: `03-status-and-notes`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- Run every step in one shell after: `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; J='Content-Type: application/json'`.
- A task exists: `ID=$($TS new "VAL0103 status")`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `$TS status $ID in-progress; $TS field $ID "(d['status'], [a['kind'] for a in d['activity']])"` | `200`, then `('in-progress', ['created', 'started'])` |
| 2 | `$TS status $ID in-progress; $TS field $ID "len(d['activity'])"` | `200`, then `2` |
| 3 | `$TS status $ID open; $TS field $ID "(d['status'], d['activity'][-1]['kind'], d['activity'][-1]['text'])"` | `200`, then `('open', 'edited', 'moved it back to Open')` |
| 4 | `$TS status $ID done; $TS field $ID "(d['status'], d['done']['by'], d['done']['at'] is not None, d['activity'][-1]['kind'], d['activity'][-1]['by']['id'])"` | `200`, then `('done', {'id': 'maya', 'name': 'Maya Okafor'}, True, 'done', 'maya')` |
| 5 | `$TS status $ID open; $TS field $ID "(d['status'], d['done'], d['activity'][-1]['kind'])"` | `200`, then `('open', None, 'reopened')` |
| 6 | `curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/tasks/$ID/notes -H "$O" -H "$J" -d '{"text":"  VAL0103 the lab answers Thursday  "}'; $TS field $ID "(d['activity'][-1]['kind'], d['activity'][-1]['text'], d['activity'][-1]['by']['name'])"` | `201`, then `('note', 'VAL0103 the lab answers Thursday', 'Maya Okafor')` |
| 7 | `curl -s -w ' %{http_code}' -X POST $T/tasks/$ID/notes -H "$O" -H "$J" -d '{"text":"   "}'` | Ends with ` 400` and the body contains `"code":"task-note-required"` |
| 8 | `curl -s -w ' %{http_code}' -X PUT $T/tasks/$ID/status -H "$O" -H "$J" -d '{"status":"later"}'` | Ends with ` 400` and the body contains `"code":"task-invalid"` |
| 9 | `curl -s -w ' %{http_code}' -X PUT $T/tasks/no-such-task/status -H "$O" -H "$J" -d '{"status":"done"}'; echo; curl -s -w ' %{http_code}' -X POST $T/tasks/$ID/notes -H 'X-Organization-Id: other-org' -H "$J" -d '{"text":"x"}'` | Both lines end with ` 404` and contain `"code":"task-not-found"` |
| 10 | `$TS field $ID "[a['kind'] for a in d['activity']]"` | `['created', 'started', 'edited', 'done', 'reopened', 'note']` |
| 11 | `curl -s $T/openapi/v1.json \| python3 -c "import sys;t=sys.stdin.read();print('SetTaskStatus' in t, 'AddTaskNote' in t)"` | `True True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0103
```
