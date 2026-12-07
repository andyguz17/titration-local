# Validation 04 · The split of conversation and artifact

Feature: `shell-frame` · Epic: `01-ui-frame-parts` · Ticket: `04-split`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Catalog http://localhost:6106.
```

Ready when: GET http://localhost:6106 answers 200.

## Preconditions

- The browser window is 1440 px wide and 900 px high.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6106/iframe.html?id=patterns-split--default&viewMode=story and read `getBoundingClientRect()` of `[data-slot="split-conversation"]` and `[data-slot="split-artifact"]` | The conversation column's width is 440 (±1); the artifact panel's left equals the column's right (±1) and its right equals the right edge of `[data-slot="split"]` (±1) |
| 2 | Set `scrollTop = 300` on the scrolling element of `[data-slot="split-artifact"]`, then read `scrollTop` of `[data-slot="split-conversation-body"]` | The panel's `scrollTop` is 300; the conversation body's `scrollTop` is 0 |
| 3 | Set `scrollTop = 300` on `[data-slot="split-conversation-body"]`, then read the position of `[data-slot="split-conversation-foot"]` | The body's `scrollTop` is 300; the foot's bottom equals the column's bottom (±1), the same as before the scroll |
| 4 | Read `document.scrollingElement.scrollHeight` and `clientHeight` | They are equal: the page itself does not scroll |
| 5 | Open http://localhost:6106/iframe.html?id=patterns-split--artifact-closed&viewMode=story | There is no `[data-slot="split-artifact"]`; the width of `[data-slot="split-conversation"]` equals the width of `[data-slot="split"]` (±1) |
| 6 | Open http://localhost:6106/iframe.html?id=patterns-split--default&viewMode=story&globals=theme:dark | The story renders both parts; an ancestor of the split (or `html`) carries `data-theme="dark"` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
