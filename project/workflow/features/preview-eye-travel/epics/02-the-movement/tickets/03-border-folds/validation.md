# Validation 03 · The border folds into the rule

Feature: `preview-eye-travel` · Epic: `02-the-movement` · Ticket: `03-border-folds`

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
| 1 | Make an analysis and get a preview. Press the eye ("See it full size") and wait 6 seconds. Film, for 15 seconds, a press of "Add to analysis" in the frame | nothing travels from the conversation; the border becomes solid, narrows towards the left and ends as the rule on the left of the part; then the tag "New in version 2" is there |
| 2 | Look at the same pictures | the figure is in every one, in the same place |
| 3 | Read the conversation and the version line | "You added … to the analysis", "added at the end · Take it out" and "Version 2"; the version line has "1 new in this version". The list of versions has exactly versions 1 and 2 |
| 4 | Get another preview, press its eye, wait 6 seconds, and film a press of "Add to analysis" in the box of the conversation | the same fold as step 1, and "Version 3" |
| 5 | Get another preview and film, for 15 seconds, a press of "Add to analysis" without the eye | the copy travels and, once in, the same fold ends as the rule; "Version 4" |
| 6 | Get another preview, press its eye and wait 6 seconds. Block every request of the browser to http://localhost:3100 and http://localhost:5262, and any request that carries the add through http://localhost:5274, then press "Add to analysis" in the frame | the frame is still there with the figure, a message above its foot says it could not be added, and no fold is seen. Unblock: the button works again and the part is added |
| 7 | Reload the page and film 5 seconds without pressing anything | nothing folds; the last part added has its rule and its tag |
| 8 | Set the browser to reduced motion, get another preview, press its eye, and film a press of "Add to analysis" | no fold in any picture; the part has its rule and its tag |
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
