# Validation 04 · The read of one view or calculation across Conversations

Feature: `study-resources` · Epic: `03-reads` · Ticket: `04-one-resource`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_one with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one). From the read of the Conversation take the `name` of a resource with `origin` `already-there` and `kind` `view`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s "http://localhost:3200/study/resources/view/<name>?range=today"` | 200; `figures.conversations` 1 or more; `conversations` holds the Conversation of the precondition; `ways` and `days` are present |
| 2 | `curl -s -o /dev/null -w "%{http_code}" "http://localhost:3200/study/resources/view/none?range=today"` | 404 |
| 3 | `curl -s -X POST http://localhost:3200/study/mcp -H "content-type: application/json" -H "accept: application/json, text/event-stream" -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'` | the result names `study_get_resource` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
