# Validation 02 · The confirmation card draws what the Assistant sends

Feature: `tasks-assistant` · Epic: `03-confirmation-card` · Ticket: `02-generic-card`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200` and `curl -s http://localhost:3200/health` contains `"mcp":"available"`.

## Preconditions

- `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh"` (test helper: `new "<line>" [dueOn] [reference json]`, `field <id> '<python over d>'`, `ids <status> <text>`, `tomorrow`, `close <text>`).
- Browser 1440 × 900. The Assistant panel is `aside[aria-label=Assistant]`. "Wait" means until the composer shows `Send` again (up to 180 s). Each step that types to the Assistant types the quoted text exactly and presses Enter.
- The person of the Organization is Maya Okafor.
- No open task matches VAL0302: `$TS ids open VAL0302` prints an empty line. If not, report `precondition: VAL0302 tasks exist`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks`, click `Ask`. Type "Make tasks from these notes: VAL0302 call the lab about the cultures. VAL0302 book the room for Thursday. VAL0302 send the minutes. VAL0302 review figure 3 by tomorrow."; wait until a button whose name begins `Accept` shows (up to 180 s) | One card in the Assistant panel whose title contains "4 tasks"; four rows, each containing "VAL0302" and "for Maya Okafor"; a button named exactly `Accept 4 tasks`; a `Reject` button |
| 2 | `$TS ids open VAL0302` | An empty line |
| 3 | Type "Drop the minutes one"; wait until a button whose name begins `Accept` shows | Exactly one button whose name begins `Accept` in the panel, named `Accept 3 tasks`; its card has three rows and none contains "minutes" |
| 4 | Click `Accept 3 tasks`; wait | No button whose name begins `Accept` remains; the answer says the tasks were created |
| 5 | `for i in $($TS ids open VAL0302); do $TS field $i "d['origin']['kind']"; done` | Three lines, each `assistant` |
| 6 | Type "Create a task: VAL0302 rejected one"; wait for the `Accept 1 task` button; click `Reject`; wait; then `$TS ids open "VAL0302 rejected"` | The button `Accept 1 task` showed; after Reject no button whose name begins `Accept` remains; the shell prints an empty line |
| 7 | Type "Fix the typo in the task 'VAL0302 call the lab about the cultures': the line should end with 'culture results' instead of 'cultures'. Change only that."; wait; then `$TS ids open "culture results"` | No button whose name begins `Accept` appeared; the shell prints one id |
| 8 | Type "Move all my open tasks whose line contains VAL0302 to next Monday"; wait for a button whose name begins `Accept`; then `for i in $($TS ids open VAL0302); do $TS field $i "d['dueOn']"; done` | A card with three rows and a button whose name begins `Accept` and contains `change`; the shell prints three values that are not all the same date |
| 9 | Click that Accept button; wait; run the same loop | Three identical dates |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh close VAL0302
```
