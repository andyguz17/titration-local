# Validation 03 · Read one question step by step

Feature: `assistant-study` · Epic: `03-reading-and-export` · Ticket: `03-read-question`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web, start a new conversation and ask "How many patients are there, by gender? Answer in the conversation, with no analysis." Wait until the Assistant has finished its answer. Take the Conversation's `id` and its question's `id` from `curl -s "http://localhost:3300/study/period?range=today"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s "http://localhost:3300/study/conversations/<id>/questions/<questionId>"` | 200 with `figures` and `steps`; at least one step is a tool with `sent` and `back` not empty, and at least one is the Assistant with text in `back` |
| 2 | `curl -s -o /dev/null -w "%{http_code}" "http://localhost:3300/study/conversations/<id>/questions/none"` | 404 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
