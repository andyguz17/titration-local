# Validation 01 · The Assistant's rule: open gets options, precise is done as asked

Feature: `assistant-options` · Epic: `04-choose-and-precise` · Ticket: `01-assistant-rule`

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
| 1 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @titration/assistant test -- agent-knowledge-files strands-assistant-harness` | 0 failed |
| 2 | In that conversation send "Show me other ways to compare the genders" and wait up to 3 minutes | the panel on the right shows, inside the page, a block with a dashed border labelled "The Assistant is waiting for your choice · not in the analysis yet"; the version line reads "Version 1"; the conversation shows, after the request, at least one sentence written by the Assistant (any wording; the line "Worked for N s" does not count) |
| 3 | Read the values shown in the first option and the values in the table of the analysis above it | every value of the option for a gender equals the table's value for that gender |
| 4 | Tick the first two options and press "Add the 2 chosen"; wait up to 3 minutes | the block is gone; the version line reads "Version 2" with a sentence beside it; the page shows two more drawings than before, where the block was |
| 5 | Click the version line (the text "Version 2") in the panel on the right so its list of versions opens, and read the entries of that list | it lists exactly two versions |
| 6 | Send "Add a bar chart of the count of patients by gender at the end" and wait up to 3 minutes | no dashed block appears at any moment after the answer ends; the version line reads "Version 3"; the last thing in the page is a bar chart; the composer's placeholder is "Ask, or say what to change on the right" |
| 7 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && ls docs/decisions \| grep -ci 'option'` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation from the list of conversations.
```
