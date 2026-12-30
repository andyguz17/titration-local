# Validation 03 · The chosen options travel, and the frame waits

Feature: `preview-eye-travel` · Epic: `03-adding-the-chosen` · Ticket: `03-options-travel`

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
- **Get options**: in the conversation send "Show me other ways to show that, as options to choose from" and wait up to 3 minutes for a box "Needs your answer" with at least two options that are drawn. If it does not come, send once "Offer me four different charts of that, as options to choose from". N is the number the head counts ("1 of N").
- Requests to the Assistant can be delayed or refused from your own script (`page.route`), never by stopping a server.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Make an analysis and get options. Scroll the page of the analysis to its top, tick two and film the press of "Add the 2 chosen" until the new version is drawn (a picture every 150 ms for 6 seconds, then one every second) | the page goes to a dashed frame "Being added to the analysis"; two copies with a coloured border travel to it from the box, one after another; both stay in the frame |
| 2 | Look at the pictures from then on | the frame and its figures are in every one until the version is drawn; then the border folds to the left into the rule and "New in version N" is there |
| 3 | Get options and press "Add all N", filming | the same, with every option that is drawn |
| 4 | Get options, press the eye of the one in view, wait 6 seconds, tick it and press "Add the 1 chosen", filming | one frame at a time on the page; it ends as the rule and the tag |
| 5 | Get options. Let the answer be taken, then make the stream of the turn fail (refuse or cut the requests to the Assistant after the choice was sent), with one option added | no frame stays on the page, the page is as before, and the turn says it failed or was interrupted, with a way to try again; the box is not back |
| 6 | Reload the page, get options, press "Source", tick one and press "Add the 1 chosen", filming | no copy travels; the part is in the newest version with its mark |
| 7 | Set the browser to reduced motion, get options, tick one and add it, filming | no copy in any picture; the part ends with its mark and is in view |
| 8 | `pnpm --filter @titration/web check` and then `pnpm --filter @titration/web test` in /home/andres/Helios/titration/.claude/worktrees/preview-eye-travel | both exit with code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
