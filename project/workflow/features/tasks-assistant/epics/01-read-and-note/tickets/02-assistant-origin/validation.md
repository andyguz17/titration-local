# Validation 02 · A task created by the Assistant keeps its Conversation

Feature: `tasks-assistant` · Epic: `01-read-and-note` · Ticket: `02-assistant-origin`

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
| 1 | `$TS raw "VAL0102 from the assistant" '{"kind":"assistant","conversation":"conv-val-0102","page":null}'` | The last line is `201`; the body has `"kind":"assistant"` and `"conversation":"conv-val-0102"` |
| 2 | `ID=$($TS ids open VAL0102)`; `$TS field $ID "(d['origin']['kind'], d['origin']['conversation'], d['activity'][0]['kind'], d['assignedTo']['name'])"` | `('assistant', 'conv-val-0102', 'created', 'Maya Okafor')` |
| 3 | `$TS raw "VAL0102 no conversation" '{"kind":"assistant","page":null}'` | The last line is `400` |
| 4 | `$TS raw "VAL0102 wrong kind" '{"kind":"by-hand","conversation":"c1","page":null}'` | The last line is `400` |
| 5 | `$TS ids open VAL0102` | Exactly one id |
| 6 | `B=$($TS new "VAL0102 by hand")`; `$TS field $B "(d['origin']['kind'], d['origin'].get('conversation'))"` | `('by-hand', None)` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh close VAL0102
```
