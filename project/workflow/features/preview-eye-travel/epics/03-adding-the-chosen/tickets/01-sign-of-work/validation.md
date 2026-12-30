# Validation 01 · A sign of work from the click to the new version

Feature: `preview-eye-travel` · Epic: `03-adding-the-chosen` · Ticket: `01-sign-of-work`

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
| 1 | Make an analysis and get options. Tick two and press "Add the 2 chosen"; take a picture at once and then one every 250 ms until the conversation says a new version was made | in the first pictures the controls of the box are off and its button is busy |
| 2 | Look at every picture | in each one there is either the busy box or a running line "Adding the 2 chosen to the analysis"; none has neither |
| 3 | Read the conversation | "You chose" with the two names, "Worked for …", and the line of the version made |
| 4 | Get options again and press "Add all N" | the line reads "Adding the N chosen to the analysis" with that number, until the version is made |
| 5 | Get options again. Refuse every request that sends the answer to the Assistant, tick one and press "Add the 1 chosen" | the box stays with its tick and "Not sent · the Assistant did not take your answer, try again"; the version did not change. Stop refusing |
| 6 | Send "Show me two more ways" in the composer and take a picture every 250 ms until the box is back | a running line "Drawing more options" is seen |
| 7 | Press "Cancel" | "You cancelled the options"; no line of adding; the version did not change |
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
