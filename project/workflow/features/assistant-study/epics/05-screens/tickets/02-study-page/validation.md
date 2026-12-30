# Validation 02 · The page Study

Feature: `assistant-study` · Epic: `05-screens` · Ticket: `02-study-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474/study answers 200 and the page shows the title "Study".

## Preconditions

- In the web, start a new conversation and ask "How many patients are there, by gender? Answer in the conversation, with no analysis." Wait until the Assistant has finished its answer.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474 and look at the menu | An entry "Study" in the foot of the menu |
| 2 | Click it | The address ends in `/study`; the title is "Study"; four figures; a list headed "Needs attention" with "Urgent", "Watch" and "Note"; a list headed "Conversations" that holds the conversation of the precondition |
| 3 | Click "Slow" in "Needs attention" | The panel on the right is titled "Slower than usual" with the tag "Watch"; the address holds `insight=slow` |
| 4 | Reload the page | "Slow" is still picked |
| 5 | Click "Everything" | The panel is titled "The week, question by question" and every Conversation is listed again |
| 6 | Point at a square of the panel | The line under the squares names a day and how long the person waited |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
