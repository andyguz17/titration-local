# Validation 01 · Notes and edits made through the Assistant

Feature: `tasks-assistant` · Epic: `01-read-and-note` · Ticket: `01-note-author-mark`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

- `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ID=$($TS new "VAL0101 call the lab")`; `$TS note $ID "waiting on the lab" assistant` | Prints a 2xx code |
| 2 | `$TS field $ID "(d['activity'][-1]['kind'], d['activity'][-1].get('via'))"` | `('note', 'assistant')` |
| 3 | `$TS note $ID "second note"`; `$TS field $ID "d['activity'][-1].get('via')"` | A 2xx code, then `None` |
| 4 | `curl -s -o /dev/null -w '%{http_code}' -X PUT http://localhost:5362/tasks/$ID -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -d "$(curl -s http://localhost:5362/tasks/$ID -H 'X-Organization-Id: northgate-health' | python3 -c "import json,sys; d=json.load(sys.stdin); print(json.dumps({'line':'VAL0101 call the lab today','details':d['details'],'dueOn':d['dueOn'],'reference':d['reference'],'via':'assistant'}))")"`; then `$TS field $ID "(d['line'], d['activity'][-1]['kind'], d['activity'][-1].get('via'))"` | `200`, then `('VAL0101 call the lab today', 'edited', 'assistant')` |
| 5 | `$TS note $ID "x" robot`; `$TS field $ID "len([a for a in d['activity'] if a['kind']=='note'])"` | `400`, then `2` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh close VAL0101
```
