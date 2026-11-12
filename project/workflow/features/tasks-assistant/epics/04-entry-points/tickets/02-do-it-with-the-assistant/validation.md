# Validation 02 · Do it with the assistant

Feature: `tasks-assistant` · Epic: `04-entry-points` · Ticket: `02-do-it-with-the-assistant`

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
| 1 | `ID=$($TS new "VAL0402 tighten the safety paragraph" "" '{"kind":"page","label":"Reports","href":"/reports","id":null,"version":null}')`. Open `http://localhost:5374/tasks?task=$ID` (the id in place of `$ID`); click `Do it with the assistant` | The Assistant panel opens with a context chip containing "VAL0402 tighten the safety paragraph"; no turn was sent |
| 2 | Type "What is this task about? Answer with its line and the name of the thing it points at."; wait | The answer contains "VAL0402 tighten the safety paragraph" and "Reports" |
| 3 | Type "Do it: rewrite the safety paragraph of the report."; wait | The answer says it has no tool to do that (or cannot change reports) yet; no button whose name begins `Accept` shows |
| 4 | Type "Mark it done"; wait; then `$TS field $ID "d['status']"` | The answer says the person marks it themselves; the shell prints `open` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh close VAL0402
```
