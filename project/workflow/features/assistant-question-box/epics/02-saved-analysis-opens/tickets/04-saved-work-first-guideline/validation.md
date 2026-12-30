# Validation 04 · The Assistant's guideline: saved work comes first

Feature: `assistant-question-box` · Epic: `02-saved-analysis-opens` · Ticket: `04-saved-work-first-guideline`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- In the web, start a new conversation and ask QUESTION = "How many patients do we have in each age group?". Wait until an analysis is open on the right, choose "Save to Library" and wait for "Saved" in its header. Note its name as NAME and its version as V.
- `GET http://localhost:6062/library` with the header `X-Organization-Id: northgate-health`: note the number of items of kind analysis as COUNT. No other saved analysis about age groups exists; if one does, delete it in the Library first.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Start a new conversation, with nothing open on the right, and write QUESTION again; wait for the turn to end | The panel on the right shows NAME with "Saved" in its header |
| 2 | Read the list at the end of the turn | It has the line "Opened NAME, your saved analysis, on version V · Open a different one" |
| 3 | `GET http://localhost:6062/library` with the header | The number of items of kind analysis is COUNT |
| 4 | Open the list of conversations and the conversation of step 1; look at the panel | Only NAME is open; no second analysis was made in this conversation |
| 5 | Look at the whole turn | No question box and no question about a version was shown |
| 6 | Start another new conversation and ask "How many lab orders are there per status?" (nothing saved about it); wait for the turn to end | No saved analysis opens: the turn has no "Opened" line and nothing marked "Saved" is shown (answering in text or making a new analysis is the Assistant's judgement) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
In http://localhost:6074/library select the row of NAME and delete it. Delete the three conversations.
```
