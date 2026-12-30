# Validation 01 · The code editor can wrap long lines

Feature: `study-step-json` · Epic: `01-step-content-as-code` · Ticket: `01-editor-wraps-long-lines`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 2 is up (the orchestrator starts it with stack.py). Component library http://localhost:6206.

Ready when: GET http://localhost:6206 answers 200.

## Preconditions

None. The stories carry their own example data. A story opens at `http://localhost:6206/iframe.html?id=<id>&viewMode=story`.

**The measure.** Where a step says "measure", evaluate:

```js
() => {
  const scroller = document.querySelector('.cm-scroller');
  const line = parseFloat(getComputedStyle(document.querySelector('.cm-content')).lineHeight);
  const heights = [...document.querySelectorAll('.cm-line')].map((l) => l.getBoundingClientRect().height);
  return { sideways: scroller.scrollWidth - scroller.clientWidth, tallestInRows: Math.round(Math.max(...heights) / line), chips: document.querySelectorAll('.cm-fold-chip').length };
}
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `code-codeeditor--wrapped-lines` at 900 by 900, wait until `.cm-content` exists and measure | `sideways` is 1 or less; `tallestInRows` is 4 or more |
| 2 | Take a screenshot | Every number stands beside the first row of its line, and the rows below it have no number |
| 3 | Set the window to 500 wide, wait 1 second and measure | `sideways` is 1 or less; `tallestInRows` is larger than in step 1 |
| 4 | Click the first button named "Fold" and measure | `chips` is 1 |
| 5 | Click the button named "Unfold" and measure | `chips` is 0 |
| 6 | Open `code-codeeditor--foldable-sections` at 900 by 900, wait until `.cm-content` exists and measure | `tallestInRows` is 1 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it).

```sh
nothing
```
