# Validation 04 · The panel state is stored only when it changes

Feature: `web-responsiveness` · Epic: `01-conversation-stays-responsive` · Ticket: `04-web-dock-persist-on-change`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300. Commands run in /home/andres/Helios/titration/.claude/worktrees/web-responsiveness.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200.

## Preconditions

- Every command below is prefixed with `. /home/andres/Helios/titration/.claude/toolchain/env.sh && `.
- Tickets 01, 02 and 03 of this epic are done (this validation also checks the epic live).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web exec vitest run src/stores/assistant.persist.test.ts --reporter=verbose` | Exit code 0. The output lists as passed: "a streamed turn writes nothing to the browser store", "opening, closing, resizing and switching tabs each write once", "a stored panel state from before is restored" |
| 2 | `pnpm --filter @titration/web check` | Exit code 0 |
| 3 | Open http://localhost:5474/ at 1440 × 900; if the field "Message to the Assistant" is not shown, press the button "Ask"; start a new Conversation | The field "Message to the Assistant" is shown and empty |
| 4 | Type "Write the numbers from 1 to 1000, one per line, nothing else." and press Enter; wait until the text "200." is visible in the answer | "200." becomes visible within 120 s and the button "Stop" is shown |
| 5 | One page evaluation: `() => Date.now()` | It returns within 2 s of being sent |
| 6 | One page evaluation that scrolls the Conversation's scroll area to the top and returns its `scrollTop` after 3,000 ms | Returns 0 (the view stayed at the top while text kept arriving) |
| 7 | One page evaluation: `() => Object.keys(localStorage).filter(k => k.startsWith("titration.")).map(k => [k, localStorage.getItem(k).length])`, run twice 5 s apart while the answer still streams | Both results are equal |
| 8 | Press the button "Stop" | Within 2 s the turn shows "Stopped" and the button "Stop" is gone |
| 9 | Read the answer text | It starts with "1." and contains "200."; it does not contain "1000." |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
