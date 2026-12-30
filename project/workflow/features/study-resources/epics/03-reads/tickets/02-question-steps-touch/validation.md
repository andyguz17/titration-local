# Validation 02 · The steps of a question say what they touched

Feature: `study-resources` · Epic: `03-reads` · Ticket: `02-question-steps-touch`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_step with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one). From the read of the Conversation take the question number of the moment whose `verb` is `made` and whose `name` is `study_check_step`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Request the read of that question as `services/assistant/README.md` (section "Study") gives its address | 200; one step has `touched` with an entry `verb` `made`, `kind` `view`, `name` `study_check_step` |
| 2 | Look at the first step of the same answer | it has `touched` and it is a list |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
