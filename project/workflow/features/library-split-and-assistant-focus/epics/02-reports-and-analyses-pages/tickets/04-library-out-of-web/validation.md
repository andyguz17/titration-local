# Validation 04 · No Library in the web app's words; the button is Save

Feature: `library-split-and-assistant-focus` · Epic: `02-reports-and-analyses-pages` · Ticket: `04-library-out-of-web`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- A conversation with a new, unsaved analysis on the right (ask the Assistant for one).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Look at the analysis panel's head | A button reads exactly Save; no word Library anywhere on the page |
| 2 | Click Save | The panel says it is saved, without the word Library |
| 3 | Open Analyses | The analysis is listed |
| 4 | Run `grep -rniw library /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/apps/web/src /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/packages/ui/src | grep -v '"/library'` | Prints nothing |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
