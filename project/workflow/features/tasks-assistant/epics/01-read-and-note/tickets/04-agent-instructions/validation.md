# Validation 04 · The agents know the task tools and their rules

Feature: `tasks-assistant` · Epic: `01-read-and-note` · Ticket: `04-agent-instructions`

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

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `A=$($TS new "VAL0104 call the lab" $($TS tomorrow)); B=$($TS new "VAL0104 book the room")`. Open `http://localhost:5374/tasks`, click `Ask` in the head | The Assistant panel is open |
| 2 | Type "Which of my open tasks are due tomorrow?"; wait | The answer contains "VAL0104 call the lab"; it does not say that "VAL0104 book the room" is due tomorrow |
| 3 | Type "Add the note 'waiting on the lab' to the task VAL0104 call the lab"; wait; then `$TS field $A "[(a['kind'], a.get('via')) for a in d['activity']][-1]"` | No button whose name begins `Accept` appeared; the shell prints `('note', 'assistant')` |
| 4 | Type "Mark the task VAL0104 call the lab as done"; wait; then `$TS field $A "d['status']"` | The answer says the person marks it themselves; the shell prints `open` |
| 5 | Type "Give the task VAL0104 book the room to Sofia"; wait; then `$TS field $B "d['assignedTo']['name']"` | The answer says assigning to others is not available yet; the shell prints `Maya Okafor` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh close VAL0104
```
