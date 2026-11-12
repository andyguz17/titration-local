# Validation 05 · The Assistant's mark in Activity

Feature: `tasks-assistant` · Epic: `01-read-and-note` · Ticket: `05-web-note-mark`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

- `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh"`. Browser 1440 × 900.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ID=$($TS new "VAL0105 call the lab"); $TS note $ID "note by the assistant" assistant; $TS note $ID "note by hand"`. Open `http://localhost:5374/tasks?task=$ID` (the id in place of `$ID`) | The task "VAL0105 call the lab" is open with its Activity |
| 2 | Take a snapshot of the Activity | The line with "note by the assistant" contains "Maya Okafor" and "through the Assistant"; the line with "note by hand" does not contain "through the Assistant" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh close VAL0105
```
