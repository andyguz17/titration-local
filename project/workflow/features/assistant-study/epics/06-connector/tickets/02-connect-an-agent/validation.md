# Validation 02 · "Connect an agent" on Study

Feature: `assistant-study` · Epic: `06-connector` · Ticket: `02-connect-an-agent`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474/study answers 200.

## Preconditions

- none

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/study and click "Connect an agent" | A box in the page shows `{WEB}/api/assistant/study/mcp` and a button "Copy" |
| 2 | Click "Copy" | The button says "Copied" |
| 3 | Click "Connect an agent" again | The box is gone |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
