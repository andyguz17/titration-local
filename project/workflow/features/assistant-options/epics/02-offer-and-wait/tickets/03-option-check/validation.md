# Validation 03 · Each option is checked before it is offered

Feature: `assistant-options` · Epic: `02-offer-and-wait` · Ticket: `03-option-check`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200.

## Preconditions

- An analysis made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table" and wait until the panel on the right shows the page and the version line reads "Version 1" (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && pnpm --filter @titration/assistant test -- offer` (source `/home/andres/Helios/titration/.claude/toolchain/env.sh` first) | the run ends with 0 failed, and at least one passed test whose name mentions a calculation the analysis does not have |
| 2 | In that conversation send "Show me other ways to compare the genders" and wait up to 3 minutes | the panel on the right shows, inside the page, a block with a dashed border labelled "The Assistant is waiting for your choice · not in the analysis yet" |
| 3 | Look at every option in the block | each of the 2 to 6 options shows a drawing or a table with values; none shows an error text and none is empty |
| 4 | Open the version list from the version line | it lists exactly one version |
| 5 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -ci 'checked before' services/assistant/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Press Cancel in the block, then delete the conversation from the list of conversations.
```
