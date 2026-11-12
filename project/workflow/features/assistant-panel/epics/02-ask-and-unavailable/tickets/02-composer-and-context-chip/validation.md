# Validation 02 · Composer and context chip

Feature: `assistant-panel` · Epic: `02-ask-and-unavailable` · Ticket: `02-composer-and-context-chip`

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
| 1 | Press Control+J; snapshot the region named "Assistant" | A text box named "Message to the Assistant" with placeholder "Ask about this page"; a chip reading "Home"; a button "Send" that is disabled |
| 2 | Type "How many runs failed this week?" in the text box and press Enter | The region shows the turn "How many runs failed this week?" and under it "The Assistant is not connected yet. Your question is kept in this conversation." |
| 3 | Snapshot the text box | Empty and focused; "Send" disabled |
| 4 | Type "Second line test", press Shift+Enter | No new turn appears; the text box holds two lines |
| 5 | Clear the text box; type "List every source that stopped receiving since the weekend please" and click "Send" | A second turn with that text and the unavailable sentence under it |
| 6 | Click a different sidebar entry (for example "Sources"); snapshot the chip | The chip reads that entry's label |
| 7 | Search the region's text and the attributes `aria-label`, `title`, `placeholder` inside it for "chat", case-insensitive | No match |
| 8 | Stop the dev server; run `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# dev server already stopped in step 8
```
