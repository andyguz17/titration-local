# Validation 03 · Clock instructions and docs

Feature: `assistant-context-and-tools` · Epic: `01-assistant-clock` · Ticket: `03-clock-instructions-and-docs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: http://localhost:5374 answers 200 and `curl -s -o /dev/null -w "%{http_code}" http://localhost:3200/health` prints 200.

## Preconditions

- Open http://localhost:5374/analyses and note whether an analysis named "Weekly pending rate" already exists, so the new one can be told apart.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/analyses/new, open the Assistant dock, send "Create an analysis called Weekly pending rate in Discharge with the pending-at-discharge rate per week for the last twelve months ending today, and open it" (if the Assistant asks a question that is not about a date, pick its first option) and wait for the Plan card (at most 3 minutes) | A Plan card appears. No message of the Assistant before it asks for today's date, an end date or a yyyy-MM-dd value |
| 2 | Click "Approve plan" and wait until the Plan finishes (at most 8 minutes) | The URL is an Editor (`/analyses/<id>`) of an analysis named "Weekly pending rate"; no question card or message asked for a date |
| 3 | Read the whole Conversation | It contains no sentence asking what today's date is |
| 4 | `tail -30 /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/docs/decisions/0018-assistant-contract.md` | An amendment dated 2026-11-09 that mentions the clock, the Organization's time zone and UTC |
| 5 | `grep -rniE "ask (the person )?for (today|the date)" /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/services/assistant/.agent` | Either no line, or only lines that say never to ask |
| 6 | In `/home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools` run `pnpm --filter @titration/assistant test` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Leave the analysis "Weekly pending rate" for manual validation.

```sh
nothing
```
