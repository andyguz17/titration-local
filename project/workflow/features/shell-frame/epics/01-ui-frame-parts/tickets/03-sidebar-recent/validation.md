# Validation 03 · The Recent section of the menu

Feature: `shell-frame` · Epic: `01-ui-frame-parts` · Ticket: `03-sidebar-recent`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Catalog http://localhost:6106.
```

Ready when: GET http://localhost:6106 answers 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6106/iframe.html?id=components-sidebar--recent&viewMode=story | The text "Recent" is visible with "See all" on the same line to its right; five rows follow |
| 2 | Find the row whose text starts with "Pending tests at discharge by service line" | Its height equals one line of text and its `scrollWidth` is greater than its `clientWidth` |
| 3 | Count the rows with `aria-current="page"` under Recent | Exactly 1 |
| 4 | Open http://localhost:6106/iframe.html?id=components-sidebar--recent-disabled&viewMode=story and click the first row and "See all" | Each of the five rows and "See all" is disabled (`aria-disabled="true"` or `disabled`); the page URL does not change after the clicks |
| 5 | Open http://localhost:6106/iframe.html?id=components-sidebar--recent-empty&viewMode=story | "Recent" and "See all" are visible; there are 0 rows under them and no other text in that section |
| 6 | Open http://localhost:6106/iframe.html?id=components-sidebar--recent-rail&viewMode=story | Neither "Recent" nor "See all" is visible |
| 7 | Open http://localhost:6106/iframe.html?id=components-sidebar--recent&viewMode=story&globals=theme:dark | The story renders with five rows; an ancestor of the menu (or `html`) carries `data-theme="dark"` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
