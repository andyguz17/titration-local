# Validation 03 · The name in the header, rename by double click, and the lines of the turn

Feature: `assistant-question-box` · Epic: `04-playbook-name-and-details` · Ticket: `03-name-in-the-header-and-turn-lines`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. Colours and sizes are not checked.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200.

## Preconditions

- None. The steps create their own playbook with the first message "A playbook about how long lab results take after discharge".

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6074, go to Playbooks, choose New playbook, send the message of the preconditions and wait until the turn ends (up to 5 minutes) | The header shows a name and, beside it, exactly "named by the Assistant · double click to rename" |
| 2 | Read the list at the end of the Assistant's turn | One line starts with "Named this playbook" and ends with the name shown in the header; another reads "Wrote what it is for, the questions it answers and the Guide, from what we built · Details" |
| 3 | Choose "Details" in that line | The Details view opens. It has no field named "Guide for the Assistant" and no text "assumed by the Assistant" |
| 4 | Look at the composer | Its placeholder reads "Say what to change in the playbook or its details" |
| 5 | Open the Analyses view and look at the composer | The placeholder is another sentence |
| 6 | Double click the name in the header, type "Validation 04-03", press Enter | The header shows "Validation 04-03"; the words "named by the Assistant" are gone; the conversation shows "Renamed by you · the Assistant no longer changes the name" |
| 7 | Reload the page | The lines of steps 2 and 6 are still in the conversation and the header reads "Validation 04-03" |
| 8 | Send "Call it Validation 04-03 again" and wait until the turn ends | The header reads "Validation 04-03 again", without "named by the Assistant" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```
In the studio of that playbook choose the bin "Discard this playbook" and confirm.
```
