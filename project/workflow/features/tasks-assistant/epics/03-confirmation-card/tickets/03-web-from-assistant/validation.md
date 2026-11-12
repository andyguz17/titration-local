# Validation 03 · From the Assistant

Feature: `tasks-assistant` · Epic: `03-confirmation-card` · Ticket: `03-web-from-assistant`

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
| 1 | `$TS raw "VAL0303 orphan" '{"kind":"assistant","conversation":"conv-that-does-not-exist","page":null}'`; `O=$($TS ids open "VAL0303 orphan")`. Open `http://localhost:5374/tasks?task=$O` (the id in place of `$O`) | The row "VAL0303 orphan" contains "From the Assistant"; the task's From reads "From the Assistant"; no link named "Open the Conversation" |
| 2 | Click `Ask` in the head. Type "Create a task: VAL0303 call the lab"; wait for the button `Accept 1 task`; click it; wait | The answer says the task was created |
| 3 | Reload the page; close the Assistant panel if it is open; click the row "VAL0303 call the lab" | From reads "From the Assistant" with a link "Open the Conversation" |
| 4 | Click "Open the Conversation" | The Assistant panel opens and shows a turn containing "VAL0303 call the lab" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh close VAL0303
```
