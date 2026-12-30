# Validation 02 · The Assistant writes the name and details unprompted and keeps them in line

Feature: `assistant-question-box` · Epic: `04-playbook-name-and-details` · Ticket: `02-assistant-writes-and-keeps-details`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. What the Assistant wrote is never compared with a text: only that it is there.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200.

## Preconditions

- None. The steps create their own playbook with the first message "A playbook about blood cultures still pending at discharge".

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6074, go to Playbooks, choose New playbook, send the message of the preconditions and wait until the turn ends (up to 5 minutes). Send nothing else | The studio shows one analysis tab and a name in the header that is not empty |
| 2 | Open Details | "Name" and "What it is for" have text; "Questions it answers" lists at least one question |
| 3 | Open Source | A Guide file is listed; opening it shows text |
| 4 | Note the questions listed in Details. Send "Add an analysis of which services order the most blood cultures" and wait until the turn ends | The studio shows a second analysis tab |
| 5 | Open Details | "Questions it answers" has text and its list is not identical to the one noted in step 4 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```
In the studio of that playbook choose the bin "Discard this playbook" and confirm.
```
