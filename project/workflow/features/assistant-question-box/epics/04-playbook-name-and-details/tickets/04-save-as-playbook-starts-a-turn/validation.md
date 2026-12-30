# Validation 04 · Save as playbook starts a turn of the Assistant

Feature: `assistant-question-box` · Epic: `04-playbook-name-and-details` · Ticket: `04-save-as-playbook-starts-a-turn`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200.

## Preconditions

- An analysis of your own: open http://localhost:6074, start a new conversation, send "Show me how many patients we have by gender" and wait until an analysis is open on the right (up to 5 minutes). If the Assistant asks a question first, answer it and wait again.
- Double click the analysis's name in its header, type "Validation 04-04 analysis", press Enter.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Choose "Save as playbook" in the analysis header. Type nothing | The playbook studio opens; the conversation shows "You chose Save as playbook"; the Assistant starts working |
| 2 | Count the tags "You chose Save as playbook" in the conversation | Exactly one |
| 3 | Wait until the turn ends (up to 5 minutes) and read the header | The name is "Validation 04-04 analysis" and the words "named by the Assistant" are not beside it |
| 4 | Open Details | "What it is for" has text and "Questions it answers" lists at least one question |
| 5 | Reload the page | Exactly one tag "You chose Save as playbook"; Details still filled |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```
In the studio choose the bin "Discard this playbook" and confirm. The conversation can stay.
```
