# Validation 01 · Made what was there, made and never used, ran the same again

Feature: `study-resources` · Epic: `04-resource-rules` · Ticket: `01-three-rules`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_rules with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one). Then ask in the same conversation: "Thank you, that is all." and wait.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s "http://localhost:3200/study/conversations/<id>"` | 200; if the resource `study_check_rules` has `neverUsed: true`, `insights` holds one of kind `made-never-used`; if it has `uses` 1 or more, `insights` holds none of that kind |
| 2 | `curl -s "http://localhost:3200/study/period?range=today"` | 200; the list of insights holds the kinds `made-what-was-there`, `made-never-used` and `ran-the-same-again` only when their count is 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
