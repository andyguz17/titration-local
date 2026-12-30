# Validation 02 · Assistant: the conversation list can keep or drop a set of ids

Feature: `library-split-and-assistant-focus` · Epic: `03-what-it-saved` · Ticket: `02-list-filter-by-ids`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- Three conversations exist (create them at http://localhost:5274).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | POST http://localhost:5274/api/assistant/conversations/search with body {"ids":[<first>,<second>],"mode":"only"} | 200; exactly those two conversations |
| 2 | POST the same with mode except | 200; the third and neither of the two |
| 3 | GET http://localhost:5274/api/assistant/conversations | 200; all three, as before |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
