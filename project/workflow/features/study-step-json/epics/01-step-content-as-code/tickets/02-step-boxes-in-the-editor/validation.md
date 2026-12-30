# Validation 02 · The boxes of a step use the code editor, read-only

Feature: `study-step-json` · Epic: `01-step-content-as-code` · Ticket: `02-step-boxes-in-the-editor`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.

Ready when: GET http://localhost:5374/study answers 200.

## Preconditions

Create the recorded question; it prints `seeded`:

```sh
sh /home/andres/Helios/titration/.claude/workflow/features/study-step-json/epics/01-step-content-as-code/tickets/02-step-boxes-in-the-editor/seed.sh
```

A step is picked by clicking its row in the list "Steps". After picking, wait 2 seconds.

**The measure.** Where a step says "measure", evaluate:

```js
() => [...document.querySelectorAll('section[aria-label="The step picked"] [data-slot="code-editor"]')].map((box) => {
  const content = box.querySelector('[data-slot="code-editor-content"]');
  const lines = [...box.querySelectorAll('.cm-line')].map((l) => l.textContent);
  const colours = new Set([...box.querySelectorAll('.cm-line span')].map((s) => getComputedStyle(s).color));
  const wide = [content, ...content.querySelectorAll('*')].some((e) => ['auto', 'scroll'].includes(getComputedStyle(e).overflowX) && e.scrollWidth > e.clientWidth + 1);
  return {
    header: box.querySelector('[data-slot="code-editor-header"]').textContent, text: content.textContent.slice(0, 200), lines: lines.slice(0, 20),
    colours: colours.size, sideways: wide, height: Math.round(content.getBoundingClientRect().height), chips: box.querySelectorAll('.cm-fold-chip').length,
  };
})
```

**The clipboard.** Before a step that copies, evaluate `() => { navigator.clipboard.writeText = async (t) => { window.copied = t; }; }`; afterwards read `() => window.copied`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/study/step-json-check/q1 at 1440 by 1000 and pick row 2, `hfs_run_sql`. Measure | Two boxes. Both `header` contain "JSON" and "Copy" |
| 2 | Read `lines` of the first box | `{`, then `"peek": false` and `"limit": 100` (either order) each on its own line, indented by two spaces, then `}` |
| 3 | Read `lines` of the second box | The second line is `  "line": "Read 2 rows",`; one line reads `"service": "Cardiology",` and the next `"orders": 42`; no line contains `"text":` or a backslash |
| 4 | Read `colours` of the second box, and take a screenshot | `colours` is 3 or more; field names, texts and numbers have different colours; the captions "What it sent" and "What came back" stand above the boxes |
| 5 | In "What came back" click the first button named "Fold", then measure | `chips` of the second box is 1 |
| 6 | Set up the clipboard and click Copy of "What came back" | The button reads "Copied"; the text copied contains `"Cardiology"` and `"Oncology"`, is indented, and `JSON.parse` of it has `data.rows` with 2 items |
| 7 | Click into the content of "What came back", type `zzz`, then measure | No box contains "zzz" |
| 8 | Press Tab three times | The focus has left that box |
| 9 | Pick row 3, the failed one. Measure | The second box has a `header` with "Text" and "Copy", its `text` contains `column "requester_service" does not exist`, and `colours` is 1 or less |
| 10 | Pick row 2 again and measure | `chips` is 0 in both boxes |
| 11 | Pick row 4, `titration_get_document`. Measure | The second box has "Text" in its `header` and its `text` contains "Section 4.2 names the ordering service." |
| 12 | Pick row 1. Measure | The first box has "JSON" in its `header`; `sideways` is false in every box; the second box has "Text" and contains "Look at the orders" |
| 13 | Pick row 5, `titration_list_views`, then at once pick row 6 and row 5 again. Measure | Each pick changes the heading within 2 seconds; the second box has "JSON" in its `header`, a `height` of 322 or less and `sideways` false |
| 14 | Scroll the content of that box down by 2000 px and take a screenshot | Later rows show, coloured; the header with Copy is still in place |
| 15 | Pick row 2, evaluate `() => document.documentElement.classList.add('dark')`, measure and take a screenshot | `colours` of the second box is 3 or more and every text is readable on the dark ground |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it).

```sh
sh /home/andres/Helios/titration/.claude/workflow/features/study-step-json/epics/01-step-content-as-code/tickets/02-step-boxes-in-the-editor/seed.sh remove
```
