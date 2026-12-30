# Validation 02 · Open a saved analysis in this conversation

Feature: `assistant-question-box` · Epic: `02-saved-analysis-opens` · Ticket: `02-open-saved-in-this-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- In the web, start a new conversation (conversation A) and ask "How many encounters are there per month?". Wait until an analysis is open on the right, choose "Save to Library" and wait for "Saved" in its header. Note its name as NAME, the version of its version line as V and its "Data as of" as D.
- `GET http://localhost:6062/library` with the header `X-Organization-Id: northgate-health`: note the number of items of kind analysis as COUNT.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Start a new conversation (conversation B) and write "Open my saved analysis NAME" (with the real name) | When the turn ends, the panel on the right shows an analysis whose header name is NAME, with "Saved" in the header |
| 2 | Read the version line of the panel | It shows version V and a "Data as of" equal to or later than D |
| 3 | Read the address of the page | It is the address of conversation B and carries an `analysis` parameter |
| 4 | Reload the page | The same analysis is open on the right in conversation B |
| 5 | `GET http://localhost:6062/library` with the header | The number of items of kind analysis is COUNT; the item of NAME has version V |
| 6 | In conversation B ask "Show only the last 6 months" and wait for the version line to change | The version line shows the version after V, and the turn's list of what changed has a line for that version |
| 7 | Open conversation A from the list of conversations | The analysis NAME is still listed there and opens on the right |
| 8 | Open the browser console of conversation B and read its errors | No error mentions "This conversation has no such analysis" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
In http://localhost:6074/library select the row of NAME and delete it. Delete conversations A and B.
```
