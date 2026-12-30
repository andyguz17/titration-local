# Validation 03 · The connector lets an agent flag, remove a flag and mark reviewed

Feature: `study-resources` · Epic: `05-open-flags` · Ticket: `03-connector-flag-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_connector with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -X POST http://localhost:3200/study/mcp -H "content-type: application/json" -H "accept: application/json, text/event-stream" -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'` | the result names `study_add_flag`, `study_remove_flag`, `study_mark_reviewed` and `study_get_resource` besides the four read tools |
| 2 | Call `study_add_flag` through http://localhost:5374/api/assistant/study/mcp (`tools/call`) with the Conversation `<id>`, kind "Check connector", urgency `note`, a note and the agent name "Validator agent" | a result with the id of the flag |
| 3 | `curl -s "http://localhost:3200/study/conversations/<id>"` | its insights hold "Check connector" with `foundBy` `agent` and `name` "Validator agent" |
| 4 | Call `study_remove_flag` with that id and read the Conversation again | the flag is no longer listed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
