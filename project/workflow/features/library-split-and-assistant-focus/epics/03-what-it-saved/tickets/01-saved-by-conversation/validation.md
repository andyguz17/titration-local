# Validation 01 · Titration: saved items of many conversations in one read

Feature: `library-split-and-assistant-focus` · Epic: `03-what-it-saved` · Ticket: `01-saved-by-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- One conversation with a saved analysis and a report made from it, and one conversation with nothing saved (create them in the web app as in epic 02). Take both conversation ids from the address /conversations/<id>.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | GET http://localhost:5274/api/titration/conversations/saved?ids=<first>&ids=<second> | 200; the first entry's saved has one analysis and one report with their names; the second's saved is empty |
| 2 | GET http://localhost:5274/api/titration/conversations/saved/ids | 200; ids contains the first id and not the second |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
