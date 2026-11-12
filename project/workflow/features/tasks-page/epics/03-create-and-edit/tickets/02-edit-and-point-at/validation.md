# Validation 02 · Edit a task and point it at something

Feature: `tasks-page` · Epic: `03-create-and-edit` · Ticket: `02-edit-and-point-at`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

Run in one shell:

```sh
TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'
AID=$(curl -s -X POST $T/analyses -H "$O" -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"VAL0302 Wombat discharges","periodStart":"2026-07-01","periodEnd":"2026-09-30"}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")
A=$($TS new "VAL0302 edit me" "" '{"kind":"page","label":"Reports","href":"/reports","id":null,"version":null}')
B=$($TS new "VAL0302 point me"); echo $A $B
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks?task=<the first id printed>` and click Edit | The label "Edit task"; What to do holds "VAL0302 edit me"; For "Maya Okafor" disabled; About shows "Reports" with an ×; buttons Save and Cancel; the address contains `view=edit`; the row is still selected in the list |
| 2 | Click Save without changing anything. In the shell: `$TS field $A "len(d['activity'])"` | The task is shown again; the shell prints `1` |
| 3 | Click Edit, replace the line with `VAL0302 edited line`, click Save | The title and the list row say "VAL0302 edited line"; Activity ends with "Maya Okafor changed the line" |
| 4 | Click Edit, click the × of About, click Save | About says "Not about anything in the app"; Activity ends with "pointed it at nothing" |
| 5 | Click Edit, empty What to do, click Save | "Write what to do." shows; the form is still open |
| 6 | Click Cancel | The task is shown with the title "VAL0302 edited line" |
| 7 | Open `http://localhost:5374/tasks?task=<the second id printed>` and click "Point it at something" | A search field is focused under About with a Cancel link; For, By when, From and Activity are still visible |
| 8 | Click Cancel | About says "Not about anything in the app · Point it at something" again |
| 9 | Click "Point it at something", type `wombat`, click the row "VAL0302 Wombat discharges" | About shows "Analysis" and "VAL0302 Wombat discharges" with Open; the address still contains `task=` and no `view=edit`; Activity ends with "pointed it at VAL0302 Wombat discharges" |
| 10 | In the shell: `$TS field $B "(d['reference']['kind'], d['reference']['label'], d['line'])"` | `('analysis', 'VAL0302 Wombat discharges', 'VAL0302 point me')` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0302
curl -s -o /dev/null -X DELETE http://localhost:5362/analyses/$AID -H 'X-Organization-Id: northgate-health'
```
