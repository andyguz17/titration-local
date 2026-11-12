# Validation 01 · New task by hand

Feature: `tasks-page` · Epic: `03-create-and-edit` · Ticket: `01-new-task-form`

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
AID=$(curl -s -X POST $T/analyses -H "$O" -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"VAL0301 Quokka readmissions","periodStart":"2026-07-01","periodEnd":"2026-09-30"}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")
read O0 P0 D0 T0 M0 <<< "$($TS counts)"; echo $AID $T0
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks/new` | The title "What needs doing?"; fields "What to do" with the hint "One line with a verb.", "Details (optional)", "For" showing "Maya Okafor" and disabled, "By when (optional)", "About" showing "Nothing in particular"; buttons Create and Cancel; no list of analyses, transforms or sources is visible |
| 2 | Click Create | "Write what to do." shows under What to do; the address is still `/tasks/new` |
| 3 | Focus About | A popup shows the hint "Type to search analyses, transforms, sources and pages" and no group "The page you came from" |
| 4 | Press Escape. Type `VAL0301 nothing in particular` in What to do | "Write what to do." is gone |
| 5 | Click Create | The address contains `task=`; the title is "VAL0301 nothing in particular"; From "Created by hand"; By when "No date"; About "Not about anything in the app"; the row is in the Open list |
| 6 | In the shell: `read O1 P1 D1 T1 M1 <<< "$($TS counts)"; echo $((T1-T0))` | `1` |
| 7 | Open `http://localhost:5374/reports`, then click Tasks in the sidebar, then New task. Focus About | The popup shows the group "The page you came from" with a row "Reports", and the hint row |
| 8 | Type `quokka` in About | The popup shows a group "Analyses" with one row "VAL0301 Quokka readmissions", "Quokka" marked; no "Reports" row and no hint row |
| 9 | Click that row | About is closed and shows "Analysis · VAL0301 Quokka readmissions" with an × |
| 10 | Click the × | About shows "Nothing in particular" |
| 11 | Focus About, type `quokka`, choose the row again. Type `VAL0301 about an analysis` in What to do, set By when to tomorrow's date (the value printed by `$TS tomorrow`), click Create | The task opens: About shows "Analysis" and "VAL0301 Quokka readmissions" with Open; By when contains "tomorrow" |
| 12 | Click Open in About | The address contains `/analyses` and the id printed first by the preconditions |
| 13 | Go back, click New task, type `VAL0301 never created`, click Cancel. In the shell: `$TS ids open "VAL0301 never" \| wc -w` | The address is `/tasks`; the shell prints `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0301
curl -s -o /dev/null -X DELETE http://localhost:5362/analyses/$AID -H 'X-Organization-Id: northgate-health'
```
