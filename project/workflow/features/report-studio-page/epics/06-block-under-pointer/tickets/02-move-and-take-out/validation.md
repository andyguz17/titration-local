# Validation 02 · Move and take out with the bar

Feature: `report-studio-page` · Epic: `06-block-under-pointer` · Ticket: `02-move-and-take-out`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`.

## Preconditions

Titration requests carry `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya'`; `T=http://localhost:5962`. "Read the report" means `curl -s $T/reports/pages/R` with those headers. "Count the versions" means `curl -s -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' $T/reports/pages/R/versions | python3 -c 'import json,sys;print(len(json.load(sys.stdin)["items"]))'`. Sending a message: fill the composer and press Enter once; never click the send button afterwards (while a turn runs it is Stop).

- Conversation K with report R, made through the product: open `http://localhost:5974` and send exactly `Make a small analysis of the patients by gender with a row of numbers, one chart and one table.` Wait up to 300 s until the analysis is open on the right and the send button is no longer Stop. Press `Save to Library`. Press `Create report` and wait up to 300 s until the report is open on the right and its header shows neither `Being made` nor `Updating`. Note K from `/conversations/K` and R from `report=R` in the address.
- The parts of the analysis on the report page are drawn inside the frame `artifact-frame.html`; point at a part by hovering the frame. The bar and its buttons are plain page content, outside the frame.
- "Point away" means hover the title of the report in the header of the panel.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Read the report and count the versions | 200; `blocks` starts with the place `Opening`, ends with the place `For decision`, and holds at least two blocks of `kind` `part` between them; note the first two parts as P1 and P2 with their `id` and `title` (T1, T2), `analysis.id` as A and `analysis.version` as AV, and the count as N |
| 2 | Hover the part P2 on the page | P2 has a thin outline and, above its top right corner, a bar on one line: `From the analysis` and three icon buttons named `Move up`, `Move down`, `Take out of the report` (each name is also the button's tooltip); the page holds exactly one button named `Take out of the report` |
| 3 | Hover the dashed line `Write an opening here, or ask the Assistant to write it`, then point away | In neither case is a button named `Move up`, `Move down` or `Take out of the report` visible on the page |
| 4 | Hover P2 and press `Move up`. Read the report, count the versions, `curl -s $T/reports/pages/R/versions` | On the page P2 is now above P1; in the service P2 is at P1's earlier place and P1 at P2's, every other block where it was; the count is N+1; the newest version's `change` is `{"action":"moved","title":"T2"}` and its `madeWith` is `person`; the version button shows a new version and beside it `Moved · T2`; the Conversation shows no new line |
| 5 | Hover P2 and press `Move up` again. Read the report; hover P2; press `Move up`; count the versions | After the first press P2 is the first block of `blocks` and the count is N+2; then its `Move up` is shown off (disabled), `Move down` and `Take out of the report` are not; the press on the off button changes nothing and the count stays N+2 |
| 6 | Read the report and note the last block of `kind` `part` as PL, its `title` as TL (it may be P1). Hover PL and press `Move down`. Read the report; hover PL; press `Move down`; count the versions | After the first press PL is the last block of `blocks`, the count is N+3 and the version button shows `Moved · TL`; then its `Move down` is shown off and the second press leaves the count at N+3 |
| 7 | Hover P1 and press `Take out of the report`. Read the report, count the versions, `curl -s $T/analyses/A` | P1 is no longer on the page; `blocks` holds no block with P1's id; the count is N+4; the version button shows `Removed · T1`; the report's `analysis.version` and the analysis's `version` are both still AV |
| 8 | Click the dashed line `Write an opening here, or ask the Assistant to write it`, type `VALMOVE text.`, click the title of the report in the header. Hover the typed text | The bar shows above the typed text with the three buttons and no label; the tag `Typed by you` is still on the text |
| 9 | Press `Move down` on the typed text; count the versions | The typed text changed place with the block under it; the version button shows `Moved · Opening`; the count is N+6 (one for the typing, one for the move) |
| 10 | Send exactly `Write two sentences at the place For decision of this report: the committee should review this every month.` Wait up to 300 s until the send button is no longer Stop. Read the report and note the `title` of the block with `writtenBy` `assistant` as TA. Count the versions. Hover that text on the page, then press `Take out of the report`; read the report and count the versions | Before the press the bar reads `Written by the Assistant` and the three buttons; after it the text is no longer on the page, the dashed line `Write what you want the committee to decide` is back at the text's position, the service holds a block of `kind` `place` titled `For decision` there, the count of versions grew by exactly one with the press, and the version button shows `Removed · TA` |
| 11 | Press the version button and read the list | Newest first; the top row reads `Removed · TA` and carries `Latest`; the list holds rows reading `Moved · Opening`, `Edited · Opening`, `Removed · T1`, `Moved · TL` and `Moved · T2`; the row of the version the Assistant made in step 10 reads the `change.sentence` the service lists for it, not one of those labels. Close the list |
| 12 | Count the versions and note it as M. In the browser run once: `() => { const f = window.fetch; window.fetch = (u, o) => String(u && u.url ? u.url : u).includes('/blocks/') ? Promise.reject(new TypeError('offline')) : f(u, o); }`. Hover P2 and press `Move down`. Count the versions. Reload the page | Before the reload: P2 is where it was, exactly one error line shows in the report panel (its words are not checked), and the count is M |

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
