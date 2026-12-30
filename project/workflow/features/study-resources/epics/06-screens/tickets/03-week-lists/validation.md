# Validation 03 · The first page: one list of what needs attention, and what was made and used

Feature: `study-resources` · Epic: `06-screens` · Ticket: `03-week-lists`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_week with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/study | "Needs attention" is one list with no group headings and no row "Everything"; under the panel a switch with "Conversations" picked |
| 2 | Pick "Today" as the period and click "What it made and used" | four figures and two groups; the first group lists `study_check_week`; the address changed |
| 3 | Reload | "What it made and used" is still picked |
| 4 | Click a row of "Needs attention" if there is one | the heading shows "Show everything"; clicking it shows every Conversation again |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
