# Validation 03 · Ticked on arrival, after a reload and after more options

Feature: `assistant-options-non-chart` · Epic: `03-already-on-the-page` · Ticket: `03-web-ticks-on-arrival`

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
| 1 | Read the block without reloading | its label reads "The Assistant is waiting for your choice · the page is unchanged until you choose"; at least one option is ticked and every ticked option's line starts "On the page today · "; every other option that can be ticked has a line starting "New · " and is not ticked; no option has a drawing; the foot starts with a number followed by " on the page today, nothing new chosen."; the buttons are "Cancel" and a disabled "Use the N chosen" with N the number of ticked options; there is no "Add all" |
| 2 | Reload the page and wait for the conversation and the panel | the same options are ticked |
| 3 | Tick the first option whose line starts "New · " (if there is none, write "show me more" in the field, press "More options", wait up to 3 minutes and tick one there) | the foot reads "N on the page today, 1 new chosen." and the primary is enabled and reads "Use the N+1 chosen" |
| 4 | Untick the first option whose line starts "On the page today · " | the foot ends with the name of that option followed by " leaves the page."; the primary's number went down by one |
| 5 | Tick that option again, press the primary and wait up to 3 minutes | the block is gone; the version line reads "Version 2"; the conversation shows "Answered: " followed by the names that were ticked; the top of the page holds one more choice than before |
| 6 | Run `pnpm --filter @titration/web test -- offer` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart | exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
