# Validation 02 · The app: foot control, Ctrl/⌘ B, and nothing else moves the menu

Feature: `shell-sidebar-collapse` · Epic: `02-control-and-shortcut` · Ticket: `02-web-control-and-shortcut`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py, after building @helios/ui so the web serves the new control). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and the page shows the menu groups Work, Data, Explore, Manage.

## Preconditions

- The browser window is 1440 px wide or more.
- Before step 1, run in the page `localStorage.removeItem('titration.shell')` and reload, so the menu starts expanded.

## Steps

"The menu" is the element with the accessible name "Sidebar". Widths are read with one `browser_evaluate` each (`getBoundingClientRect().width`), tolerance 1 px.

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274 | The menu is 295 px wide; at its foot there is a button named "Collapse menu"; no button named "Expand menu" |
| 2 | Count buttons named "Collapse sidebar" or "Expand sidebar" | `0` |
| 3 | Click "Collapse menu" | The menu is 76 px wide; the button is now named "Expand menu" with `aria-expanded="false"`; the text "Analyses" is not visible in the menu |
| 4 | Evaluate `localStorage.getItem('titration.shell')` | A string containing `collapsed` |
| 5 | Hover the "Reports" entry of the menu | A tooltip with the text "Reports" appears |
| 6 | Hover the "Expand menu" button | A tooltip containing "Expand menu" and the key "B" appears |
| 7 | Reload the page | The menu is still 76 px wide with the button "Expand menu" |
| 8 | Click the "Analyses" entry | The Analyses page opens; the menu is still 76 px wide |
| 9 | Click on the page heading (so no field has the focus), then press Control+B | The menu is 295 px wide with the button "Collapse menu" |
| 10 | Press Control+B again | The menu is 76 px wide |
| 11 | Press Control+K, and with the palette's text field focused press Control+B, then Escape | The menu is still 76 px wide |
| 12 | Press `?` | The shortcuts list shows "Collapse or expand the menu"; press Escape to close it |
| 13 | Click "Expand menu" | The menu is 295 px wide |
| 14 | Click the "Sources" entry, then "New source" | The New source page opens; the menu is still 295 px wide with the button "Collapse menu" |
| 15 | Click "Collapse menu" on that page | The menu is 76 px wide; clicking "Expand menu" brings it back to 295 px |
| 16 | Move the pointer over the menu's right border and click it | The menu's width does not change |
| 17 | In a terminal at `/home/andres/Helios/titration/.claude/worktrees/shell-sidebar-collapse`: `grep -c 'issues/100\|pull/' ROADMAP.md; grep -ci 'collapses to its icons' ROADMAP.md` | First number `1` or more; second `1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (the menu is left expanded)
```
