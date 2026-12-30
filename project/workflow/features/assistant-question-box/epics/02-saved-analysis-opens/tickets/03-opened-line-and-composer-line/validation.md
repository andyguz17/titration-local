# Validation 03 · The line that says which analysis was opened, and the line under the composer

Feature: `assistant-question-box` · Epic: `02-saved-analysis-opens` · Ticket: `03-opened-line-and-composer-line`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- In the web, start a new conversation and ask "How many lab reports are there per year?". Wait until an analysis is open on the right, choose "Save to Library" and wait for "Saved" in its header. Note its name as NAME and its version as V.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Start a new conversation and write "Open my saved analysis NAME" (with the real name); wait for the turn to end | The panel on the right shows NAME with "Saved" in its header |
| 2 | Read the list at the end of the turn | One line reads "Opened NAME, your saved analysis, on version V · Open a different one" |
| 3 | Look at where the line is | It is in the list after the Assistant's answer; no other "Opened" text appears between the paragraphs of the answer or above the conversation |
| 4 | Press Tab until "Open a different one" has the focus | It takes the focus and is a link |
| 5 | Read the line under the composer | "You are working on your saved analysis. A change you ask for becomes version W." where W is the version after V |
| 6 | Read the composer's placeholder | "Ask, or say what to change on the right" |
| 7 | Reload the page | The same line of step 2 shows in the turn, and the line of step 5 under the composer |
| 8 | Double click the name in the header, type NAME-2 and press Enter | The header shows NAME-2 and the line of the turn reads "Opened NAME-2, your saved analysis, on version V · Open a different one" |
| 9 | Ask "Add the percentage of the total per year" and wait for the next version | The version line shows the version W; the line under the composer now names the version after W |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
In http://localhost:6074/library select the row of NAME-2 and delete it. Delete the two conversations.
```
