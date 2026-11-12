# Validation 04 · Palette Ask hand-off

Feature: `assistant-panel` · Epic: `02-ask-and-unavailable` · Ticket: `04-palette-ask-handoff`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- Open http://localhost:5184 (Home), run `localStorage.clear()` with the evaluate tool, reload. The Assistant panel is closed.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Press Control+K; type "Which sources stopped receiving?"; choose the row starting with "Ask" | The palette is closed; the region named "Assistant" is visible; a selected tab reads "Which sources stopped receiving?"; the turn "Which sources stopped receiving?" is shown with "The Assistant is not connected yet. Your question is kept in this conversation." under it |
| 2 | Press Control+K; type "Compare Q3 with Q2"; choose the Ask row | Two tabs; "Compare Q3 with Q2" is selected with its turn and the unavailable sentence |
| 3 | Click the tab "Which sources stopped receiving?" | Exactly one turn is shown, "Which sources stopped receiving?" |
| 4 | Click the toggle "All conversations"; press Control+K; leave the field empty; choose the Ask row | The palette closes; the list shows exactly two conversations |
| 5 | Stop the dev server; run `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# dev server already stopped in step 5
```
