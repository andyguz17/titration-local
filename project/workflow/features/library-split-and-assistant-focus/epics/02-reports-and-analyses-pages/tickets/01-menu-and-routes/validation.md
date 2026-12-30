# Validation 01 · Menu items and routes for Analyses and Reports

Feature: `library-split-and-assistant-focus` · Epic: `02-reports-and-analyses-pages` · Ticket: `01-menu-and-routes`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- One analysis saved and one report made from it: in a conversation at http://localhost:5274 ask the Assistant to make an analysis of tests pending at discharge, click Save, then ask it to make a report from it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274 | The menu reads New conversation, Search, Playbooks, Reports, Analyses, Tasks; Search cannot be clicked; Data and Admin at the foot |
| 2 | Click Analyses | The address is http://localhost:5274/analyses and Analyses is marked current |
| 3 | Click Reports | The address is http://localhost:5274/reports and Reports is marked current |
| 4 | Open http://localhost:5274/library | The not-found page |
| 5 | On Analyses, click the saved analysis's name | The address is /analyses/<id> and the analysis is shown |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
