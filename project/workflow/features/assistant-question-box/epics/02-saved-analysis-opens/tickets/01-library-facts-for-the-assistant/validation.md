# Validation 01 · Library items tell the latest version's sentence and date

Feature: `assistant-question-box` · Epic: `02-saved-analysis-opens` · Ticket: `01-library-facts-for-the-assistant`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- In the web, start a new conversation and ask "How many patients are there by gender?". Wait until an analysis is open on the right, choose "Save to Library" and wait for "Saved" in its header. Note its name as NAME.

## Steps

Requests to titration carry the header `X-Organization-Id: northgate-health`.

| # | Do | Expect |
|---|---|---|
| 1 | `GET http://localhost:6062/library` | 200; one item has `title` equal to NAME and `kind` analysis |
| 2 | Read that item | It has `latestChangeAt`, a UTC instant of today, and the key `latestChange` (text or null). Note `version` as V and `latestChangeAt` as T |
| 3 | In the same conversation ask "Add the share of each gender as a percentage" and wait until the version line of the panel shows a higher version | The version line shows a version after V |
| 4 | `GET http://localhost:6062/library` and read the item of NAME | `version` is after V; `latestChangeAt` is later than T; `latestChange` is a non-empty text |
| 5 | Open http://localhost:6074/library | The row of NAME shows as before: no new column and no sentence under the name |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
In http://localhost:6074/library select the row of NAME and delete it.
```
