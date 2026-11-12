# Validation 02 · Dock in the Shell

Feature: `assistant-panel` · Epic: `01-dock-and-list` · Ticket: `02-dock-in-shell`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- Open http://localhost:5184 in the browser, run `localStorage.clear()` with the evaluate tool, reload.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Press Control+J | A region with accessible name "Assistant" is visible |
| 2 | Evaluate the bounding box of `[aria-label="Assistant"]` and `window.innerWidth` | Width 460 (±1); its right edge equals the window width (±1) |
| 3 | Take a snapshot | The page heading is still visible, to the left of the region |
| 4 | Click the button named "Make wider"; evaluate the region's width | 640 (±1) |
| 5 | Reload the page; evaluate the region's width | The region is visible; width 640 (±1) |
| 6 | Click "Make wider" again; evaluate the width | 460 (±1) |
| 7 | Click the button named "Close assistant" | No element `[aria-label="Assistant"]` is visible |
| 8 | Reload the page | Still no visible `[aria-label="Assistant"]` |
| 9 | Press Control+J | The region is visible again |
| 10 | Press Control+J | The region is not visible |
| 11 | Click the topbar field "Ask or search" | The command palette opens; the region is not visible |
| 12 | In the palette, field empty, choose the row starting with "Ask" | The palette is closed and the region named "Assistant" is visible |
| 13 | Evaluate the region's `innerText` plus every `aria-label`, `title` and `placeholder` attribute inside it; search the result for "chat", case-insensitive | No match |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server
```
