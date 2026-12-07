# Validation 01 · A title in the top bar

Feature: `shell-frame` · Epic: `01-ui-frame-parts` · Ticket: `01-topbar-title`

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
| 1 | Open http://localhost:6106/iframe.html?id=patterns-topbar--with-title&viewMode=story | The text "Pending tests at discharge" is visible inside the top bar (`header`), and its left edge is left of the theme toggle button |
| 2 | In the same page, compare positions | The theme toggle and the avatar are at the right end of the top bar, after the title |
| 3 | Open http://localhost:6106/iframe.html?id=patterns-topbar--long-title&viewMode=story at a 1024 px wide window | The title is on one line (its height equals one line of text), its `scrollWidth` is greater than its `clientWidth`, and the theme toggle and the avatar are visible |
| 4 | Open http://localhost:6106/iframe.html?id=patterns-topbar--default&viewMode=story | The story renders a top bar with the theme toggle and the avatar and no title text |
| 5 | Open http://localhost:6106/iframe.html?id=patterns-topbar--with-title&viewMode=story&globals=theme:dark | The story renders; an ancestor of the top bar (or `html`) carries `data-theme="dark"`; the title is visible |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
