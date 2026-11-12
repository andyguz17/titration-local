# Validation 03 · All conversations list

Feature: `assistant-panel` · Epic: `01-dock-and-list` · Ticket: `03-all-conversations-list`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- Open http://localhost:5184, run `localStorage.clear()` with the evaluate tool, reload.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Press Control+J; take a snapshot of the region named "Assistant" | A search box with placeholder "Search conversations"; the text "No conversations yet"; the text "Ask about the page you are on and the conversation appears here."; the text "Conversations are kept in this browser for each Organization, the latest 50." |
| 2 | In the same snapshot look for "On this page" and "Elsewhere" | Neither is present |
| 3 | Search the region's text for "chat", case-insensitive | No match |
| 4 | Stop the dev server; run `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; a test file for the conversation list (path containing `assistant` or `conversation`) is listed as passed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# dev server already stopped in step 4
```
