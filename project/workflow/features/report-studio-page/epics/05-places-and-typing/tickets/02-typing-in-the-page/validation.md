# Validation 02 · Typing in the page

Feature: `report-studio-page` · Epic: `05-places-and-typing` · Ticket: `02-typing-in-the-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`.

## Preconditions

Titration requests carry `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya'`; `T=http://localhost:5962`. "Count the versions" means `curl -s -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' $T/reports/pages/R/versions | python3 -c 'import json,sys;print(len(json.load(sys.stdin)["items"]))'`. Sending a message: fill the composer and press Enter once; never click the send button afterwards (while a turn runs it is Stop).

- Conversation K with report R, made through the product: open `http://localhost:5974` and send exactly `Make a small analysis of the patients by gender with a row of numbers, one chart and one table.` Wait up to 300 s until the analysis is open on the right and the send button is no longer Stop. Press `Save to Library`. Press `Create report` and wait up to 300 s until the report is open on the right and its header shows neither `Being made` nor `Updating`. Note K from `/conversations/K` and R from `report=R` in the address.
- The parts of the analysis on the report page are drawn inside the frame `artifact-frame.html`; the places for text and the texts are plain page content.
- "Leave" means click the title of the report in the header of the panel.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $T/reports/pages/R` (with the headers) and count the versions | 200; the first block has `kind` `place`, `title` `Opening`, `sentence` `Write an opening here, or ask the Assistant to write it`; the last block has `kind` `place`, `title` `For decision`, `sentence` `Write what you want the committee to decide`; note `version` as V0 and the count as N |
| 2 | Read the page of the report | Under the "Prepared by" line a dashed line with a pen icon reads `Write an opening here, or ask the Assistant to write it`; before Source another reads `Write what you want the committee to decide` |
| 3 | Click the first dashed line and type `VALTYPE one. VALTYPE two.` without leaving; then `curl -s $T/reports/pages/R` | A field for typing is where the dashed line was and holds the typed text; the service still answers `version` V0 |
| 4 | Leave; then `curl -s $T/reports/pages/R`, count the versions, and `curl -s $T/reports/pages/R/versions` | The page shows `VALTYPE one. VALTYPE two.` where the dashed line was, inside a thin border with the tag `Typed by you` at its top right; the version button shows a version other than V0 and beside it `Edited · Opening`; the service: the first block is `kind` `text`, `writtenBy` `person`, `title` `Opening`; the count is N+1; the newest version's `change` is `{"action":"edited","title":"Opening"}` and its `madeWith` is `person`; the Conversation shows no new line |
| 5 | Click the typed text, type nothing, leave. Click the dashed line `Write what you want the committee to decide`, type nothing, leave. Count the versions | The typed text and the dashed line are as before; the count is N+1 |
| 6 | Click the typed text, press End, type ` VALTYPE three.`, leave. Count the versions | The text reads `VALTYPE one. VALTYPE two. VALTYPE three.` under `Typed by you`; the count is N+2; the version button shows `Edited · Opening` |
| 7 | Click one of the parts of the analysis on the page (the row of numbers), type `999`, leave. Count the versions | No field opened; the page does not show `999`; the count is N+2 |
| 8 | Send exactly `Write two sentences at the place For decision of this report: the committee should review this every month.` Wait up to 300 s until the send button is no longer Stop. `curl -s $T/reports/pages/R` | The last dashed line is gone; in its place the page shows text with no border and no tag; the service: that block is `kind` `text`, `writtenBy` `assistant`; note its `title` as TA and its `id` as BA |
| 9 | Click that text, press End, type ` VALTYPE by hand.`, leave. `curl -s $T/reports/pages/R` | The text now sits inside the border with the tag `Typed by you` and ends with `VALTYPE by hand.`; the version button shows `Edited · TA`; every linked number that text held before the edit is still there and still a link; the service: the block BA has `writtenBy` `person` |
| 10 | Count the versions and note it as M. In the browser run once: `() => { const f = window.fetch; window.fetch = (u, o) => String(u && u.url ? u.url : u).includes('/blocks/') ? Promise.reject(new TypeError('offline')) : f(u, o); }`. Click the opening text, press End, type ` VALTYPE lost.`, leave. Count the versions | The page shows the opening text without `VALTYPE lost.` (as it was), still under `Typed by you`; exactly one error line shows in the report panel (its words are not checked); the count is M |
| 11 | Reload the page. Click the opening text, select all (Ctrl+A), press Delete, leave. Count the versions; `curl -s $T/reports/pages/R` | The dashed line `Write an opening here, or ask the Assistant to write it` is back where the text was; the count is M+1; the version button shows `Edited · Opening`; the service: the first block is `kind` `place` |
| 12 | Count the versions and note it as E. Click the dashed line `Write an opening here, or ask the Assistant to write it`, type `VALTYPE escaped.`, press Escape. Click the text of step 9, press End, type ` VALTYPE escaped.`, press Escape. Count the versions | Both fields closed; the dashed line reads its sentence and the text of step 9 reads as before; `VALTYPE escaped.` is nowhere on the page; the count is E |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X POST http://localhost:5974/api/assistant/conversations/delete -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -d '{"ids":["K"]}'
```

With K replaced by the conversation's id. The analysis saved to the Library by the precondition: in `http://localhost:5974/library`, select the analysis made in K and delete it (its report goes with it).
