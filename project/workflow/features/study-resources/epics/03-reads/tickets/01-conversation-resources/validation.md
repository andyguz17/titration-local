# Validation 01 · The read of a Conversation lists what it made and used and the moments in order

Feature: `study-resources` · Epic: `03-reads` · Ticket: `01-conversation-resources`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_conv with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s "http://localhost:3200/study/conversations/<id>"` | 200; `resources` has an entry with `name` `study_check_conv`, `kind` `view`, `origin` `made-here` |
| 2 | Look at the same answer | `resources` has an entry with `origin` `already-there` and `uses` 1 or more; every entry of `moments` has `question`, `step` and `verb` |
| 3 | In the web start another conversation, ask "Say hello in one word, use no tool.", wait, take its id from the period read and `curl -s "http://localhost:3200/study/conversations/<id2>"` | `resources` is `[]` and `moments` is `[]` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
