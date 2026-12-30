# Validation 02 · The reads list flags with the rules and say who found each

Feature: `study-resources` · Epic: `05-open-flags` · Ticket: `02-reads-carry-flags`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_reads with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one). Then `curl -s -X POST http://localhost:3200/study/flags -H "content-type: application/json" -d '{"conversation":"<id>","kind":"Check reads","urgency":"urgent","note":"left by the validation","by":{"type":"person","name":"Validator"}}'` and keep the `id` of the answer.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s "http://localhost:3200/study/period?range=today"` | the list of insights holds an entry for "Check reads" with `foundBy` `person`; no entry has a count of 0 |
| 2 | `curl -s "http://localhost:3200/study/conversations/<id>"` | its insights hold the flag with `note` "left by the validation", `foundBy` `person`, `name` "Validator" and an `id` |
| 3 | `curl -s -o /dev/null -w "%{http_code}" -X DELETE http://localhost:3200/study/flags/<flag id>` and read the Conversation again | 204; the flag is no longer listed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
