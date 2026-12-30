# Validation 03 · Conversations: What it saved and its filters

Feature: `library-split-and-assistant-focus` · Epic: `03-what-it-saved` · Ticket: `03-column-and-filters`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- Conversation A saved an analysis and made a report from it; conversation B saved nothing (create them at http://localhost:5274).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274/conversations | A's What it saved cell shows the analysis name and the report name, each with its icon; B's reads Nothing saved |
| 2 | Click the analysis name in A's cell | /analyses/<id> opens it |
| 3 | Back; click the filter Saved something | A shows, B does not |
| 4 | Click Nothing saved | B shows, A does not |
| 5 | Clear the filter | Both show |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
