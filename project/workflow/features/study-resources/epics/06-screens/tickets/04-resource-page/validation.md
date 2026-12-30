# Validation 04 · The page of one view or calculation across Conversations

Feature: `study-resources` · Epic: `06-screens` · Ticket: `04-resource-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_page with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/study, pick "Today", click "What it made and used" and click a row of "Already there, used this week" | a page whose title is that name, with figures, "How it was used", "Its uses, day by day" and "Conversations that used it" |
| 2 | Click the row of the Conversation of the precondition | the page of the Conversation opens and the address holds `thing=` |
| 3 | On that page click "Across all Conversations" | the page of the view opens again |
| 4 | Open http://localhost:5374/study/things/view/none | "Study has no record of this in the period." |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
