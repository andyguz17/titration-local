# Validation 05 · The switch and the period in every way the product is started

Feature: `assistant-study` · Epic: `02-record` · Ticket: `05-settings-in-every-stack`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200 with `study.record` `"on"`.

## Preconditions

- none

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:3300/health` | `"record":"on"` inside `"study"` |
| 2 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-study && grep -c "ASSISTANT_STUDY_RECORD\|ASSISTANT_STUDY_RETENTION_DAYS" infra/compose/compose.yaml infra/compose/.env.example .github/workflows/release.yml` | Each of the three files counts 2 or more |
| 3 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-study && grep -c "StudyRecord" apphost/apphost.cs` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
