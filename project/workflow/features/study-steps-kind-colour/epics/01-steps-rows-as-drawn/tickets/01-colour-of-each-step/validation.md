# Validation 01 · The colour of each step in its row

Feature: `study-steps-kind-colour` · Epic: `01-steps-rows-as-drawn` · Ticket: `01-colour-of-each-step`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.

Ready when: GET http://localhost:5274/study answers 200.

## Preconditions

Create the recorded question; it prints `seeded`:

```sh
sh /home/andres/Helios/titration/.claude/workflow/features/study-steps-kind-colour/epics/01-steps-rows-as-drawn/tickets/01-colour-of-each-step/seed.sh
```

**The measure.** Where a step says "measure", first move the pointer to the page title, wait 1 second, then run this with the browser's evaluate tool:

```js
() => {
  const probe = document.createElement('i');
  document.body.append(probe);
  const colour = (value) => { probe.style.color = value; return getComputedStyle(probe).color; };
  const names = Object.fromEntries([1, 2, 3, 4, 5, 6].map((n) => [colour('var(--chart-' + n + ')'), 'chart-' + n]));
  const danger = colour('var(--destructive)');
  const rows = [...document.querySelectorAll('nav[aria-label="Steps of the answer"] button')].map((row) => {
    const cells = [...row.children];
    const square = cells.find((c) => { const r = c.getBoundingClientRect(); return Math.round(r.width) === 10 && Math.round(r.height) === 10; });
    const name = cells[cells.length - 2];
    const time = cells[cells.length - 1];
    return {
      name: name.textContent, time: time.textContent, squareAt: cells.indexOf(square),
      square: square ? names[getComputedStyle(square).backgroundColor] ?? 'other' : 'none',
      timeIsDanger: getComputedStyle(time).color === danger, timeWeight: getComputedStyle(time).fontWeight,
      picked: row.getAttribute('aria-current') === 'step', ground: getComputedStyle(row).backgroundColor,
      nameWeight: getComputedStyle(name).fontWeight, height: Math.round(row.getBoundingClientRect().height),
      cut: name.scrollWidth > name.clientWidth, ellipsis: getComputedStyle(name).textOverflow,
    };
  });
  probe.remove();
  return rows;
}
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274/study/steps-colour-check/q1 at 1440 by 1000 and measure | Six rows, in this order: "The Assistant thinks", "hfs_run_sql", "The Assistant thinks again", "titration_read_the_definition_of_one_saved_analysis", "Checks the page it wrote", "The Assistant writes the answer" |
| 2 | Read `square` and `squareAt` of the same measure | `square` is, in order, chart-1, chart-5, chart-5, chart-2, chart-6, chart-3; `squareAt` is 1 in every row |
| 3 | Read `time`, `timeIsDanger` and `timeWeight` | Rows 2 and 3: "failed", true, "600". The other four: a time, false, a weight under 600 |
| 4 | Read `picked`, `ground` and `nameWeight` | Only row 2 is picked; its `ground` differs from the one the other five share; its `nameWeight` is "700", the others are under 600 |
| 5 | Read `height`, `cut` and `ellipsis` | `height` is 36 or 37 in every row; row 4 has `cut` true and `ellipsis` "ellipsis" |
| 6 | Take a screenshot and compare the squares with the bars and the legend above the list | Each square has the colour of the bar of its step and of its key in the legend |
| 7 | Click row 6 and measure | Only row 6 is picked, with the ground and the weight row 2 had in step 4; row 2 has the ground of the others and still "failed", true, "600" |
| 8 | Point at row 1 and, without moving, read the computed background colour of rows 1 and 6 | Row 1 differs from the ground it had in step 7; row 6 is the same as in step 7 |
| 9 | Press Tab until a row of Steps has the focus | The row shows a visible focus ring |
| 10 | Evaluate `() => document.documentElement.classList.add('dark')` and measure | `square` in the order of step 2; rows 2 and 3 "failed", true, "600"; only row 6 picked, with a ground of its own |
| 11 | Take a screenshot | Names, times and the word "failed" are readable on the dark ground, the picked row included |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it).

```sh
sh /home/andres/Helios/titration/.claude/workflow/features/study-steps-kind-colour/epics/01-steps-rows-as-drawn/tickets/01-colour-of-each-step/seed.sh remove
```
