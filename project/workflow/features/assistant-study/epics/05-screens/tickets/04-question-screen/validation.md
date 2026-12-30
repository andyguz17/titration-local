# Validation 04 · The screen of one question

Feature: `assistant-study` · Epic: `05-screens` · Ticket: `04-question-screen`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474/study answers 200.

## Preconditions

- In the web, start a new conversation and ask "How many patients are there, by gender? Answer in the conversation, with no analysis." Wait until the Assistant has finished its answer.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/study, open the conversation of the precondition, click its question under "Its questions" | The address is `/study/<id>/<id>`; the path reads "Study", the conversation's name, "Question 1 of 1" |
| 2 | Look at the list "Steps" | Three steps or more, numbered from 1; at least one named after a tool, the first named "The Assistant thinks" and the last "The Assistant writes the answer" |
| 3 | Click the step named after a tool | On the right its name, "What it sent" with text under it and "What came back" with text under it |
| 4 | Click "Later step" | The next step of the list is the picked one |
| 5 | Point at a bar of the lanes | A preview appears with the step's name and its time |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
