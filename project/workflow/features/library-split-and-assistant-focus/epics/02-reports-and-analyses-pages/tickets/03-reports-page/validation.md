# Validation 03 · The Reports page and the links between the two

Feature: `library-split-and-assistant-focus` · Epic: `02-reports-and-analyses-pages` · Ticket: `03-reports-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- The analysis and report of ticket 01's preconditions exist.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274/reports | Head "Reports", no tabs, the report row with its analysis under "Made from the analysis" |
| 2 | Click the analysis name in that row | /analyses/<id> opens that analysis |
| 3 | Press Back; click the report's name | /reports/<id> opens the report |
| 4 | Run `test -d /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/apps/web/src/pages/library && echo exists || echo gone` | gone |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
