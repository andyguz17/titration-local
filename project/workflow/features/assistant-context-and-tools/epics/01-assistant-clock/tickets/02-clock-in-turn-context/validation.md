# Validation 02 · Clock in the turn context

Feature: `assistant-context-and-tools` · Epic: `01-assistant-clock` · Ticket: `02-clock-in-turn-context`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: http://localhost:5374 answers 200 and `curl -s -o /dev/null -w "%{http_code}" http://localhost:3200/health` prints 200.

## Preconditions

- `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5362/organization/clock` answers 200 with `timeZone` "America/Chicago".

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `TZ=America/Chicago date "+%F %H:%M %A"` and note date, time and weekday | A line such as `2026-11-09 14:32 Monday` |
| 2 | Open http://localhost:5374, open the Assistant dock, start a new Conversation, send "What is today's date, what time is it and which time zone are you using?" and wait for the answer (at most 2 minutes) | The answer contains the date of step 1 (any spelling of the same day), a time within 5 minutes of step 1, and the text "America/Chicago"; it contains no question to the person |
| 3 | In the same Conversation send "Which weekday is it?" and wait | The answer names the weekday of step 1 |
| 4 | In `/home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools` run `pnpm --filter @titration/assistant test` | Exit code 0 |
| 5 | `grep -n "assistant.clock" /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/services/assistant/README.md` | At least one line |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
