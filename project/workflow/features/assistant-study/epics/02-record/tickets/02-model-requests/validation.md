# Validation 02 · Every time the Assistant stops to think is recorded

Feature: `assistant-study` · Epic: `02-record` · Ticket: `02-model-requests`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web, start a new conversation and ask "How many patients are there, by gender? Answer in the conversation, with no analysis." Wait until the Assistant has finished its answer.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Note `study.questions` from `curl -s http://localhost:3300/health`, do the precondition, read it again | The number is one higher |
| 2 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-study && pnpm --filter @titration/assistant test -- observed` | Exit code 0, no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
