# Validation 03 · The web: send the request, show the sets, keep the ticks

Feature: `assistant-more-options` · Epic: `02-ask-for-more` · Ticket: `03-frame-and-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200 and GET http://localhost:3600/health answers 200.

## Preconditions

- An analysis made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table" and wait until the panel on the right shows the page and the version line reads "Version 1" (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.
- Options waiting: in that conversation send "Show me other ways to compare the genders" and wait up to 3 minutes until the panel shows, inside the page, the block with a dashed border labelled "The Assistant is waiting for your choice · not in the analysis yet".
- The page of the analysis and the block are drawn inside the frame `artifact-frame.html`: read and press them through that frame, never through the main document.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Tick the first option, write "show me other kinds of chart" in the field, press "More options" and wait up to 3 minutes until new options show | the block shows two dots, the second long; the conversation on the left shows the line "More options asked: “show me other kinds of chart”" and, after it, an answer of the Assistant; the version line reads "Version 1" |
| 2 | Reload the page and wait for the conversation and the panel | the block shows two dots with the second long; pressing the first dot shows the first options with the first one ticked |
| 3 | Choose Source in the header, then Visual | Source shows code and none of the option names; Visual shows the block again with two dots |
| 4 | Write "show me simpler ones" in the field, press "More options" and wait up to 3 minutes | either three dots show with the third long and a second line "More options asked: “show me simpler ones”" is in the conversation, or two dots remain and the Assistant's last answer says it has nothing new; in both cases the field holds "show me simpler ones" |
| 5 | Go to the last page, tick the first option that can be ticked, read the primary button (it reads "Add the 2 chosen"), press it and wait up to 3 minutes | the block is gone; the version line reads "Version 2"; the conversation shows "Answered: " followed by two option names |
| 6 | Run `pnpm --filter @titration/web test -- offer` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options | exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
