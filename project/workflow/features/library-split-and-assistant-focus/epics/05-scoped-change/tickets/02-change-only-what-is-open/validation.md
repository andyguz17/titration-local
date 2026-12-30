# Validation 02 · The Assistant changes only the item in view

Feature: `library-split-and-assistant-focus` · Epic: `05-scoped-change` · Ticket: `02-change-only-what-is-open`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- One conversation with five analyses that each have a table with a Name column (ask the Assistant five times: "make a new analysis listing the patients with tests pending at discharge, with a Name column", varying the service: Oncology, Cardiology, Surgery, Medicine, Pediatrics).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open the third analysis on the right; send "remove the name column" | Only the third analysis shows a new version without the Name column; the other four keep their version and their column |
| 2 | Send "remove the name column from all of them" | The other four each get a new version without it |
| 3 | Close the right side; send "add a column with the age" | The Assistant asks which analysis before changing anything |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Delete the conversation from Conversations (select it, Delete).
