# Validation 01 · A playbook keeps who named it and which Guide points are assumptions

Feature: `assistant-question-box` · Epic: `04-playbook-name-and-details` · Ticket: `01-name-origin-and-assumptions-stored`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200.

## Preconditions

- None. The steps create their own playbook. Use a subject of your own in the first message so no other validator's playbook is confused with it: "A playbook about repeat HbA1c tests inside 90 days".

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6074, go to Playbooks, choose New playbook, send the message of the preconditions and wait until the Assistant's turn ends (up to 5 minutes) | The studio header shows a name that is not empty and, beside it, "named by the Assistant · double click to rename" |
| 2 | Reload the page | The same name with the same words beside it |
| 3 | Double click the name, type "Validation 04-01 renamed", press Enter | The header shows "Validation 04-01 renamed" and the words "named by the Assistant" are gone |
| 4 | Send "Give this playbook a better name and add one more question it answers" and wait until the turn ends | The header still shows "Validation 04-01 renamed" |
| 5 | Reload the page | The header still shows "Validation 04-01 renamed", without "named by the Assistant" |
| 6 | Open the Source view and open the Guide file | The file opens and has text |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```
In the studio of "Validation 04-01 renamed" choose the bin "Discard this playbook" and confirm.
```
