# Validation 01 · The page of a Conversation shows what it made and used

Feature: `study-resources` · Epic: `06-screens` · Ticket: `01-conversation-section`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_screen with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/study, open the Conversation of the precondition | a section titled "What it made and used" with the groups "Made here" and "Already there"; "Made here" lists `study_check_screen` |
| 2 | Look at the right of the section | "Everything, in order", then "Question 1" with rows that start with a step and one of Looked, Made, Used, Read, Failed |
| 3 | Click the row `study_check_screen` | the address holds `thing=`; the right shows only its moments and a block with what it is (a ViewDefinition naming `study_check_screen`) |
| 4 | Reload the page | the same row is still picked |
| 5 | Click its moment "Made" | the page of the question opens with a step picked whose title starts with "Made the view" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
