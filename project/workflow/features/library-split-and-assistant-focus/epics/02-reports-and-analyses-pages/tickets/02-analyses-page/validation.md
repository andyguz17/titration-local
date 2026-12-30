# Validation 02 · The Analyses page

Feature: `library-split-and-assistant-focus` · Epic: `02-reports-and-analyses-pages` · Ticket: `02-analyses-page`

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
| 1 | Open http://localhost:5274/analyses | Head "Analyses", no tabs, By playbook pressed, the analysis under its playbook group |
| 2 | Click By date | Rows without groups, newest first |
| 3 | Type zzzz-no-match in the search | The no-result state |
| 4 | Clear the search; on the analysis row click "1 report" | The address is http://localhost:5274/reports with the analysis name in the search, and the report row is listed |
| 5 | Press Back, click the analysis name | /analyses/<id> opens it |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
