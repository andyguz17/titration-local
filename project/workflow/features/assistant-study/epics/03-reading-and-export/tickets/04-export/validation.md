# Validation 04 · Export a Conversation as JSON lines

Feature: `assistant-study` · Epic: `03-reading-and-export` · Ticket: `04-export`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web, start a new conversation and ask "How many patients are there, by gender? Answer in the conversation, with no analysis." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3300/study/period?range=today"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -D - -o /home/andres/Helios/titration/.claude/worktrees/assistant-study/.study-export.jsonl "http://localhost:3300/study/conversations/<id>/export"` | Status 200, `content-type: application/x-ndjson`, a `content-disposition` with a file name |
| 2 | `node -e "require('fs').readFileSync('/home/andres/Helios/titration/.claude/worktrees/assistant-study/.study-export.jsonl','utf8').trim().split('\n').forEach(l=>JSON.parse(l));console.log('ok')"` | ok |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /home/andres/Helios/titration/.claude/worktrees/assistant-study/.study-export.jsonl
```
