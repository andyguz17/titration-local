# Validation 03 · The Assistant can bring a part into view

Feature: `library-split-and-assistant-focus` · Epic: `04-auto-scroll` · Ticket: `03-assistant-shows-a-part`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- The analysis of ticket 02's preconditions, open on the right.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Scroll the panel to the top; ask "What does the table of most common pending tests show?" | The answer is about that table and the panel shows that table |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
