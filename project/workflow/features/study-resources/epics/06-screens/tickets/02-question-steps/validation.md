# Validation 02 · The steps of a question say what they touched

Feature: `study-resources` · Epic: `06-screens` · Ticket: `02-question-steps`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_qsteps with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/study, the Conversation of the precondition, its first question | the list "Steps" has a row that reads "Made the view study_check_qsteps" |
| 2 | Click that row | the title is "Made the view study_check_qsteps"; the small line under it starts with `titration_create_view`; a line names the view with "Made here" |
| 3 | Click that line | the page of the Conversation opens and the address holds `thing=` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
