# Validation 01 · Draw the layered chart at its real width

Feature: `layered-chart-real-size` · Epic: `01-chart-keeps-its-size` · Ticket: `01-draw-at-real-width`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 2 is up (the orchestrator starts it with stack.py). Component library http://localhost:6206, web http://localhost:5374.

Ready when: GET http://localhost:6206 answers 200.

## Preconditions

None. The stories carry their own example data.

Each story opens at `http://localhost:6206/iframe.html?id=<id>&viewMode=story`. Wait until the chart shows, then 2 more seconds for its motion to end.

**The measure.** Where a step says "measure", run this in the page with the browser's evaluate tool:

```js
() => {
  const svg = [...document.querySelectorAll('#storybook-root svg[role="img"]')][0];
  const box = svg.getBoundingClientRect();
  const texts = [...svg.querySelectorAll('text')].map((t) => ({ text: t.textContent, r: t.getBoundingClientRect(), size: parseFloat(getComputedStyle(t).fontSize) * svg.getScreenCTM().a }));
  const overlaps = [];
  texts.forEach((a, i) => texts.slice(i + 1).forEach((b) => {
    if (a.r.left < b.r.right - 1 && b.r.left < a.r.right - 1 && a.r.top < b.r.bottom - 1 && b.r.top < a.r.bottom - 1) overlaps.push([a.text, b.text]);
  }));
  const buttons = [...document.querySelectorAll('#storybook-root button')].map((b) => b.getBoundingClientRect());
  return {
    width: Math.round(box.width), height: Math.round(box.height), scale: svg.getScreenCTM().a,
    sizes: [...new Set(texts.map((t) => Math.round(t.size * 10) / 10))],
    texts: texts.map((t) => t.text), overlaps,
    textsOutside: texts.filter((t) => t.r.left < box.left - 1 || t.r.right > box.right + 1).map((t) => t.text),
    buttons: buttons.length,
    buttonsOutside: buttons.filter((b) => b.left < box.left - 1 || b.right > box.right + 1).length,
  };
}
```

"Clean" means: `scale` is 1 (tolerance 0.01), `height` is 290, every value of `sizes` is 11 or 12, and `overlaps`, `textsOutside` are empty and `buttonsOutside` is 0.

**The line.** Where a step says "the line", evaluate:

```js
() => {
  const line = document.querySelector('#storybook-root button[aria-pressed="true"] > i').getBoundingClientRect();
  const x = line.left + line.width / 2;
  const centres = [...document.querySelectorAll('#storybook-root svg[role="img"] circle')].map((c) => { const r = c.getBoundingClientRect(); return r.left + r.width / 2; });
  return { line: x, distance: Math.min(...centres.map((c) => Math.abs(c - x))) };
}
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `charts-layeredchart--wide`, measure | Clean; `width` 1450; `buttons` 9; `texts` include "Question 1", "Question 2", "Question 3", "14,900 at the start" and "28,400 at the end" |
| 2 | Open `charts-layeredchart--narrow`, measure | Clean; `width` 320; `buttons` 9 |
| 3 | Open `charts-layeredchart--context`, evaluate `() => { document.querySelector('#storybook-root').style.width = '700px' }`, wait 1 second, measure | Clean; `width` 700 |
| 4 | Same page, set the width to `400px` the same way, wait 1 second, measure | Clean; `width` 400 |
| 5 | Same page, set the width back to `700px`, wait 1 second, measure | Clean; `width` 700 |
| 6 | Open `charts-layeredchart--mark-near-the-start`, measure | Clean; `width` 720; `texts` include "Tools added: the cache is thrown away" |
| 7 | Same page, take a snapshot or evaluate the left edge of that text and the centre of the second button (in page order) | The text starts to the right of the centre of the second button |
| 8 | Open `charts-layeredchart--two-points`, measure | Clean; `width` 1450; `buttons` 2 |
| 9 | Same page, click the first button, then the second | After each click the clicked button has `aria-pressed="true"` and the other `"false"`; "the line" gives a `distance` of 1.5 or less |
| 10 | Open `charts-layeredchart--wide`. Click the first, the fifth and the last button in turn, and run "the line" (below) after each | `distance` is 1.5 or less each time, and `line` grows from one click to the next |
| 11 | Same page, press Tab until a point has the focus, then Enter | The focused button shows a focus ring and gets `aria-pressed="true"` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it).

```sh
nothing
```
