# Validation 01 · The frame of a preview at full size

Feature: `preview-eye-travel` · Epic: `01-colours-of-what-is-new` · Ticket: `01-preview-frame`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:3100/health answers 200.

## Preconditions

- MANDATORY: never call any `mcp__playwright__*` tool; other validators work at the same time. Drive your own browser with a Playwright script of your own (the `playwright` package of `packages/ui/node_modules`, Chromium of `~/.cache/ms-playwright`), window 1440 by 1000, one short script per step, each under 100 seconds (longer only while the Assistant works).
- The page of the analysis is inside a frame `artifact-frame.html`: read and press what is in it through the frames. The box of a preview is in the main document.
- The Assistant's words and names are its own: never judge them.
- **Make an analysis**: on http://localhost:5274 start a new conversation, send "How are we doing on tests pending at discharge?" and wait until the turn ends and the page is drawn on the right (up to 10 minutes). If the Assistant asks something, take its first suggestion. Use your own conversation.
- **Get a preview**: in that conversation send "Is the share of pending tests going up? Just tell me here." and wait for the end of the turn. If no box says "not in the analysis yet", send once "Show me that as a chart I could add later." For another preview ask "Which tests are pending most often? Just tell me here." A box is needed after the second message.
- **Film a press**: press, and take a picture of the window every 150 ms for 5 seconds. Then look at the pictures in order. Exact times are not judged.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Make an analysis and get a preview. Press the eye ("See it full size") and wait 6 seconds | the page shows the part inside a dashed frame labelled "Preview · not in the analysis yet", with a sentence, a button "Discard" and a button "Add to analysis" under it |
| 2 | Take a picture of the frame, wait 4 seconds and take another | in both the dashes are of more than one colour (violet, pink, orange) and there is clear air between the border and the figure; the colours are in different places and the dashes in the same |
| 3 | Switch to the dark theme (the moon of the top bar) and take a picture | the label can be read and the border has the three colours. Switch back to light |
| 4 | Set the browser to reduced motion, reload, press the eye again, and take two pictures 4 seconds apart | the frame has its colours, and the two pictures of the border are the same |
| 5 | In the same conversation send "Show me other ways to show that, as options to choose from" and wait until a box "Needs your answer" is there. If the options have an eye, press it and wait 30 seconds | the option is in the same frame, labelled "Option · not in the analysis yet". If no option has an eye, this step passes |
| 6 | `pnpm --filter @helios/ui check` and then `pnpm --filter @helios/ui test` in /home/andres/Helios/titration/.claude/worktrees/preview-eye-travel | both exit with code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
