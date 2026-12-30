# Validation 01 · Leave a flag, remove a flag, mark a Conversation reviewed

Feature: `study-resources` · Epic: `05-open-flags` · Ticket: `01-flag-store-and-actions`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_flags with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w "%{http_code}" -X POST http://localhost:3200/study/flags -H "content-type: application/json" -d '{"conversation":"<id>","kind":"Check flag store","urgency":"watch","note":"left by the validation","by":{"type":"person","name":"Validator"}}'` | 201 |
| 2 | The same request with `"urgency":"high"` | 400 |
| 3 | The same request as step 1 with `"conversation":"none"` | 404 |
| 4 | `curl -s -X POST http://localhost:3200/study/reviews -H "content-type: application/json" -d '{"conversation":"<id>","by":{"type":"agent","name":"Validator"},"summary":"nothing found"}' -o /dev/null -w "%{http_code}"` | 201 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Remove the flag of step 1: take its id from `curl -s "http://localhost:3200/study/conversations/<id>"` (after ticket 02) and `curl -X DELETE http://localhost:3200/study/flags/<flag id>`.
```
