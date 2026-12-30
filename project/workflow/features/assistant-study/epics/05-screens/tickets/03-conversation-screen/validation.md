# Validation 03 · The screen of one Conversation

Feature: `assistant-study` · Epic: `05-screens` · Ticket: `03-conversation-screen`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474/study answers 200.

## Preconditions

- In the web, start a new conversation and ask "How many patients are there, by gender? Answer in the conversation, with no analysis." Wait until the Assistant has finished its answer. Then ask in the same conversation "And how many are older than 65?" and wait for the answer.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/study and click the conversation of the precondition in "Conversations" | The address is `/study/<an id>`; the path at the top reads "Study" then the conversation's name; the figures show 2 questions |
| 2 | Look under "Its questions" | Two rows, each with a bar of colours and a time in seconds |
| 3 | Click a different point of the chart "How the context grew" | The heading under the chart changes to another "Question N · the Nth time it stopped to think" and its numbers change |
| 4 | Click "Export" | A file ending in `.jsonl` downloads |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
