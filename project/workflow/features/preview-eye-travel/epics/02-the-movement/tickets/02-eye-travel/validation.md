# Validation 02 · The eye travels and lands as a preview

Feature: `preview-eye-travel` · Epic: `02-the-movement` · Ticket: `02-eye-travel`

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
| 1 | Make an analysis and get a preview. Film a press of the eye | a dashed space opens at the end of the page, a copy of the preview travels to it, and it ends as the part inside the frame "Preview · not in the analysis yet" with "Discard" and "Add to analysis" |
| 2 | Look at the conversation and the version line | the eye has `aria-pressed="true"`; "It is open at full size on the right, where it would go."; the version line reads "Version 1" |
| 3 | Press the eye again and take a picture 300 ms later | the frame is gone; the preview is in the conversation |
| 4 | Press the eye, and 1 second later press it again. Take a picture 300 ms later and another after 5 seconds | in both no copy, no space and no frame |
| 5 | Get a second preview. Press the eye of the first, wait 6 seconds, then film a press of the eye of the second | the first leaves the page at once, the second travels, and at the end only one frame is on the page |
| 6 | Close the frame with its eye. Close the analysis on the right, and film a press of an eye, for 15 seconds | the analysis opens with the frame in it, and no copy travels |
| 7 | Press "Discard" in the frame | the frame leaves the page and the conversation says "Preview discarded" |
| 8 | Set the browser to reduced motion, reload, and film a press of the eye of the other preview (get a new one if there is none) | no copy in any picture; the part ends inside its frame |
| 9 | `pnpm --filter @titration/web check` and then `pnpm --filter @titration/web test` in /home/andres/Helios/titration/.claude/worktrees/preview-eye-travel | both exit with code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
