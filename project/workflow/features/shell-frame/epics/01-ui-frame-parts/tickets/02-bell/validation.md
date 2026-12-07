# Validation 02 · A bell with a count

Feature: `shell-frame` · Epic: `01-ui-frame-parts` · Ticket: `02-bell`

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
| 1 | Open http://localhost:6106/iframe.html?id=patterns-topbar--bell&viewMode=story | Inside the top bar (`header`) there is a link with the accessible name "2 to do, opens Tasks" that shows the text "2" |
| 2 | Compare horizontal positions in the same page | The bell link is left of the theme toggle button, and the theme toggle is left of the avatar |
| 3 | Press Tab until the bell link has focus | The bell link receives focus (it is `document.activeElement`) |
| 4 | Open http://localhost:6106/iframe.html?id=patterns-topbar--bell-no-count&viewMode=story | There is a link with the accessible name "Tasks" in the top bar; its text content has no digit |
| 5 | Open http://localhost:6106/iframe.html?id=patterns-topbar--bell&viewMode=story&globals=theme:dark | The story renders; an ancestor of the top bar (or `html`) carries `data-theme="dark"`; the bell shows "2" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
