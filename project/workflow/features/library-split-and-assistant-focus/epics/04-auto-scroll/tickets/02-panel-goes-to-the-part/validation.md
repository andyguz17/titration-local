# Validation 02 · The analysis panel goes to the part the Assistant changed

Feature: `library-split-and-assistant-focus` · Epic: `04-auto-scroll` · Ticket: `02-panel-goes-to-the-part`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- A conversation with an analysis on the right that is taller than the panel, with a table at the bottom (ask the Assistant for an analysis with a trend, a breakdown by service and a table of the most common pending tests).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Scroll the panel to the top; ask "In the last table, add a column with the share of each test" | When the new version is drawn, the panel shows that table |
| 2 | Scroll the panel to the top; ask "Remove the trend figure" | The panel stays where it was |
| 3 | Ask for another change to the last table and, while it works, scroll the panel by hand | The panel stays where you scrolled |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
