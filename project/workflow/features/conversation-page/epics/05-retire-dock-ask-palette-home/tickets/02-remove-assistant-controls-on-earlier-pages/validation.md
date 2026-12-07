# Validation 02 · Remove the Assistant controls of the earlier pages

Feature: `conversation-page` · Epic: `05-retire-dock-ask-palette-home` · Ticket: `02-remove-assistant-controls-on-earlier-pages`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/organization/clock -H 'X-Organization-Id: northgate-health'` prints `200`.

## Preconditions

- The browser window is 1440 px wide. "Inside the frame" means the page shows the menu (`data-slot="sidebar"`) and the top bar (`header`) around its content.
- A draft analysis exists, its id kept in a file:

```sh
curl -s -X POST http://localhost:5462/analyses -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"CP0502 retire check","periodStart":"2026-07-01","periodEnd":"2026-09-30"}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])" > /tmp/cp0502-analysis.id; cat /tmp/cp0502-analysis.id
```

- An open task exists, its id kept in a file:

```sh
curl -s -X POST http://localhost:5462/tasks -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"line":"CP0502 retire check","details":null,"dueOn":null,"origin":{"kind":"by-hand","page":null},"reference":null}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])" > /tmp/cp0502-task.id; cat /tmp/cp0502-task.id
```

- Both commands print an id. `AID` below is the content of `/tmp/cp0502-analysis.id` and `TID` the content of `/tmp/cp0502-task.id`; type them literally in the addresses.
- `CHECK` is this expression, evaluated in the page. It answers the removed texts that are on screen, the number of controls named exactly "Ask" and the number of markers and Ask toolbars:

```js
() => {
  const text = document.body.innerText.toLowerCase();
  const texts = ["ask to add", "fix this problem", "describe it to the assistant", "draft with assistant", "ask about it", "do it with the assistant", "open the conversation", "✦"].filter((entry) => text.includes(entry));
  const ask = [...document.querySelectorAll('button, a, [role="button"], [role="menuitem"]')].filter((element) => element.textContent.trim() === "Ask").length;
  const marks = document.querySelectorAll('[data-slot="conversation-marker"],[data-slot="selection-toolbar"],[data-slot="selection-ask"],[data-slot="assistant-panel"]').length;
  return JSON.stringify({ texts, ask, marks });
}
```

- `CLEAN` means `CHECK` answered `{"texts":[],"ask":0,"marks":0}`.
- `SELECT` is this expression; it selects the text of the first block, Document or section body on screen (or of the page when there is none):

```js
() => {
  const target = document.querySelector('[data-slot="block-body"],[data-slot="document-prose"],[data-slot="rich-text-writer-text"]') ?? document.querySelector("main") ?? document.body;
  const range = document.createRange();
  range.selectNodeContents(target);
  const selection = getSelection();
  selection.removeAllRanges();
  selection.addRange(range);
  document.dispatchEvent(new Event("selectionchange"));
  return true;
}
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/analyses and wait up to 60 s for the button "New analysis" | The page is inside the frame; its head reads "Analyses"; "CP0502 retire check" is listed (open its folder if the list is grouped) |
| 2 | Evaluate `CHECK` | `CLEAN` |
| 3 | Click "New analysis" and wait up to 30 s for the text "Start from the data" | The address is http://localhost:5474/analyses/new; the page is inside the frame; "Start from the data" is listed |
| 4 | Evaluate `CHECK` | `CLEAN` |
| 5 | Open http://localhost:5474/analyses/new?start=describe and wait up to 30 s for the text "Start from the data"; evaluate `CHECK` | "Start from the data" is listed; `CLEAN` |
| 6 | Open http://localhost:5474/analyses/AID and wait up to 60 s for the text "CP0502 retire check" | The page is inside the frame and shows the analysis "CP0502 retire check" with its block list (empty) |
| 7 | Evaluate `CHECK` | `CLEAN` |
| 8 | Add a block: press the first of the buttons that add a block in the empty block list (when the list already has blocks, press "Add block" and its first item). Wait up to 30 s for a block to show in the list | One block is listed and its detail shows on the right |
| 9 | Evaluate `CHECK` | `CLEAN` |
| 10 | Evaluate `SELECT`, wait 2 s, evaluate `CHECK` | `CLEAN` |
| 11 | Open http://localhost:5474/analyses/AID/document and wait up to 60 s for the page; evaluate `SELECT`, wait 2 s, evaluate `CHECK` | The page is inside the frame; `CLEAN` |
| 12 | Open http://localhost:5474/reports and wait up to 60 s for the heading "Reports"; evaluate `CHECK` | The page is inside the frame; `CLEAN` |
| 13 | Open http://localhost:5474/reports/new and wait up to 60 s for the heading "New report"; evaluate `CHECK` | The page is inside the frame; `CLEAN` |
| 14 | Open http://localhost:5474/reports again. When the list has at least one report, open the first one, wait up to 60 s for its sections, evaluate `SELECT`, wait 2 s and evaluate `CHECK`. When the list has no report, evaluate `CHECK` on the empty list | `CLEAN` |
| 15 | Open http://localhost:5474/tasks and wait up to 60 s for the button "New task"; evaluate `CHECK` | The page is inside the frame; its head reads "Tasks"; "CP0502 retire check" is listed; `CLEAN` |
| 16 | Open http://localhost:5474/tasks?task=TID and wait up to 30 s for the detail of "CP0502 retire check"; evaluate `CHECK` | The detail shows the task's line "CP0502 retire check"; `CLEAN` |
| 17 | Mark the task done from the page with its status control and wait up to 30 s | The detail shows "Done by" followed by a name |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). A task cannot be deleted; it is left done.

```sh
curl -s -o /dev/null -X DELETE "http://localhost:5462/analyses/$(cat /tmp/cp0502-analysis.id)" -H 'X-Organization-Id: northgate-health'; curl -s -o /dev/null -X PUT "http://localhost:5462/tasks/$(cat /tmp/cp0502-task.id)/status" -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -d '{"status":"done"}'; rm -f /tmp/cp0502-analysis.id /tmp/cp0502-task.id
```
