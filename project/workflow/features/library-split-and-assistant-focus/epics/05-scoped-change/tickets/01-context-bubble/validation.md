# Validation 01 · The context bubble over the composer

Feature: `library-split-and-assistant-focus` · Epic: `05-scoped-change` · Ticket: `01-context-bubble`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- A conversation with an analysis and a report made from it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open the analysis on the right | Over the composer: On <analysis name>, in a blue-tinted pill, not grey |
| 2 | Open the report | The bubble reads On <report name> |
| 3 | Close the right side | The bubble reads On the conversation |
| 4 | Open http://localhost:5274 | No bubble on Start |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
