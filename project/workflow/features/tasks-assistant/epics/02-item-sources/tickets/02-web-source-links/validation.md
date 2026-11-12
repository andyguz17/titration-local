# Validation 02 · The sources line opens the thing

Feature: `tasks-assistant` · Epic: `02-item-sources` · Ticket: `02-web-source-links`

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
| 1 | `A=$($TS new "VAL0202 call the lab"); B=$($TS new "VAL0202 book the room")`. Open `http://localhost:5374/`, open the Assistant with `Ask` | The Assistant panel is open |
| 2 | Type "List my open tasks whose line contains VAL0202"; wait | Under the answer, links named "VAL0202 call the lab" and "VAL0202 book the room" show inside the Assistant panel |
| 3 | Click the link "VAL0202 call the lab" under the answer | The address contains `/tasks` and `task=`; the page shows the task "VAL0202 call the lab" open; the Assistant panel is still open |
| 4 | Reload the page; if the panel closed, open the same Conversation | The two links still show under that answer |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh close VAL0202
```
