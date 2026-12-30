# Validation 04 · The Assistant is told to offer only what the page does not have

Feature: `assistant-options-non-chart` · Epic: `02-only-new-things` · Ticket: `04-assistant-guidance`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200 and GET http://localhost:3600/health answers 200.

## Preconditions

- Two analyses at Version 1, each in its own new conversation, made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table, and at the top of the page a choice to pick the gender" and wait until the panel on the right shows the page with a gender choice at its top, the version line reads "Version 1" and the Assistant's answer has ended (up to 5 minutes). Call them conversation A and conversation B. Never reuse a conversation from another ticket.
- The page of the analysis and the block of options are drawn inside the frame `artifact-frame.html`: read and press them through that frame, never through the main document. The tick boxes are the elements with `role="checkbox"` (read `aria-checked`, press them with a click).
- A turn has ended when the composer accepts a new message and the conversation no longer shows the Assistant working; wait for that before reading, up to the time each step gives.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In conversation A send "What else could this page explain? Let me choose, by name only, nothing drawn" and wait up to 3 minutes for the block and the end of the turn | a block shows inside the page with at least 2 options; no tick box is ticked; no text of the block has "On the page today"; no option's name is the page's own sentence, its table of patients by gender or its gender choice; the version line reads "Version 1" |
| 2 | In conversation B send "I want to be able to filter this" and wait up to 3 minutes for the end of the turn. If the Assistant changed the page instead of offering options (the version line no longer reads "Version 1"), make a new conversation B the same way and send "Which other choices could this page have? Let me choose" | a block shows inside the page; no tick box is ticked; no text of the block has "On the page today"; no option's name is the gender choice the page has ("Gender", "Gender picker" or the like); the version line reads "Version 1" |
| 3 | In conversation B press "Cancel" in the block and wait up to 1 minute | the block is gone; the version line reads "Version 1"; the page still has its gender choice |
| 4 | In conversation B send "Take the gender choice off the page" and wait until the turn has ended (up to 6 minutes) | no block of options shows; the version line reads "Version 2"; the top of the page has no gender choice |
| 5 | `grep -c 'onPage\|arrives ticked' services/assistant/.agent/skills/product/analysis-page/SKILL.md` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart, and `grep -c 'drawn' ` on the same file | 0, then 1 or more |
| 6 | Run `pnpm --filter @titration/assistant exec vitest run src/conversation/infrastructure/agent-knowledge-files.spec.ts` in the same folder | exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. If a precondition cannot be reached because the Assistant answers "could not answer right now", report `environment: the Assistant did not answer`, not a failing step.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversations of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the ids in the page addresses>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
