# Validation 03 · Conversation tabs

Feature: `assistant-panel` · Epic: `02-ask-and-unavailable` · Ticket: `03-conversation-tabs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- Open http://localhost:5184 (Home), run `localStorage.clear()` with the evaluate tool, reload.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Press Control+J; click the button "New conversation" | A tab "New conversation" is selected; the text box "Message to the Assistant" is focused |
| 2 | Type "How many runs failed this week?" and press Enter | The selected tab reads "How many runs failed this week?" |
| 3 | Click "New conversation"; type "Compare Q3 with Q2" and press Enter | Two tabs; the selected one reads "Compare Q3 with Q2" |
| 4 | Reload the page | The panel is open with the same two tabs in the same order; "Compare Q3 with Q2" is selected and its turn is shown with the unavailable sentence |
| 5 | Click the tab "How many runs failed this week?" | Its turn "How many runs failed this week?" is shown |
| 6 | Click the tab "Compare Q3 with Q2" to select it, then click its close control (×) (the × shows on the selected tab only, as designed) | One tab remains, "How many runs failed this week?" |
| 7 | Click the toggle "All conversations" | The list shows both conversations under "On this page" (count 2); the row "How many runs failed this week?" shows "open ·" followed by a time; the row "Compare Q3 with Q2" shows no "open ·"; both rows show "Home · 1 message" |
| 8 | Click the row "Compare Q3 with Q2" | Two tabs again; "Compare Q3 with Q2" is selected |
| 9 | Close both tabs, each with the × of the selected tab (closing one selects the other) | The All conversations list is shown and the toggle "All conversations" is pressed |
| 10 | Stop the dev server; run `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# dev server already stopped in step 10
```
