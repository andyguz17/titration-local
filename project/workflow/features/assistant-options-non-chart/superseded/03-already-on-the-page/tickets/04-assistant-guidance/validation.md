# Validation 04 · What the Assistant is told about choices that are not charts

Feature: `assistant-options-non-chart` · Epic: `03-already-on-the-page` · Ticket: `04-assistant-guidance`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200 and GET http://localhost:3600/health answers 200.

## Preconditions

- An analysis with a choice at its top, made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table, and at the top of the page a choice to pick the gender" and wait until the panel on the right shows the page with that choice at its top and the version line reads "Version 1" (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.
- Options waiting: in that conversation send "I want to be able to filter this" and wait up to 3 minutes. If the Assistant changed the page instead of offering options (the version line no longer reads "Version 1"), start again with a new conversation and send "Which choices could this page have? Let me choose" as the second message. The precondition holds when the panel shows, inside the page, a block with a dashed border whose label starts with "The Assistant is waiting for your choice".
- The page of the analysis and the block are drawn inside the frame `artifact-frame.html`: read and press them through that frame, never through the main document.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Read the block | at least one option is ticked and its line starts "On the page today · "; its name refers to the choice the page has at its top (gender); at least one other option starts "New · " or reads "Not possible with your data" |
| 2 | Tick the first option whose line starts "New · " (if there is none, write "show me more" in the field, press "More options", wait up to 3 minutes and tick one there), press the primary and wait up to 3 minutes | the block is gone; the version line reads "Version 2"; the top of the page holds the choice it had and one more |
| 3 | Change the new choice at the top of the page to another of its values and wait up to 1 minute | at least one number, sentence or table row of the page changes, or the page says there is no data for that value; no error shows |
| 4 | `grep -c 'onPage' services/assistant/.agent/skills/product/analysis-page/SKILL.md` and `grep -c 'drawn' ` on the same file, in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart | 1 or more for each |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
