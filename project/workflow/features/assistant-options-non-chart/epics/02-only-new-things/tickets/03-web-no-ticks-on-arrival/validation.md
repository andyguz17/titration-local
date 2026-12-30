# Validation 03 · The web no longer carries or ticks an option on the page

Feature: `assistant-options-non-chart` · Epic: `02-only-new-things` · Ticket: `03-web-no-ticks-on-arrival`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200 and GET http://localhost:3600/health answers 200.

## Preconditions

- An analysis at Version 1, made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table, and at the top of the page a choice to pick the gender" and wait until the panel on the right shows the page and the version line reads "Version 1" and the Assistant's answer has ended (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.
- Options waiting: in that conversation send "What else could this page explain? Let me choose, by name only, nothing drawn" and wait up to 3 minutes until the panel shows, inside the page, a block with a dashed border whose label starts with "The Assistant is waiting for your choice", and the Assistant's answer has ended.
- The page of the analysis and the block are drawn inside the frame `artifact-frame.html`: read and press them through that frame, never through the main document. The tick boxes are the elements with `role="checkbox"` (read `aria-checked`, press them with a click); the hidden native inputs cannot be pressed.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Read the block without reloading | no tick box is ticked; no text of the block has "On the page today", "New · ", "leaves the page" or "Use the"; the buttons include "Cancel" and a disabled "Add the chosen"; the version line reads "Version 1" |
| 2 | Reload the page and wait for the conversation and the panel | the block shows again and no tick box is ticked |
| 3 | Tick the first tick box | the primary button is enabled and reads "Add the 1 chosen" |
| 4 | Press "Add the 1 chosen" and wait until the Assistant's answer has ended (the conversation shows text after a line that starts "Answered: "; up to 6 minutes) | the block is gone; the version line reads "Version 2"; the line "Answered: " is followed by the name of the option that was ticked and no other name |
| 5 | `grep -rn 'onPage' apps/web/src/services/assistant apps/web/src/artifact-frame apps/web/src/stores/assistant.offer.ts apps/web/src/stores/assistant.offer.test.ts` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart | prints nothing |
| 6 | Run `pnpm --filter @titration/web test` in the same folder (never in watch mode) | exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. If the precondition cannot be reached because the Assistant answers "could not answer right now", report `environment: the Assistant did not answer`, not a failing step.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
