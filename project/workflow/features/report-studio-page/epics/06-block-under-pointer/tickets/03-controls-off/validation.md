# Validation 03 · Where the controls are off

Feature: `report-studio-page` · Epic: `06-block-under-pointer` · Ticket: `03-controls-off`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`.

## Preconditions

Titration requests carry `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya'`; `T=http://localhost:5962`. "Count the versions" means `curl -s -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' $T/reports/pages/R/versions | python3 -c 'import json,sys;print(len(json.load(sys.stdin)["items"]))'`.

- Conversation K with report R, made through the product: open `http://localhost:5974`, fill the composer with exactly `Make a small analysis of the patients by gender with a row of numbers, one chart and one table.` and press Enter once (never click the send button afterwards: while a turn runs it is Stop). Wait up to 300 s until the analysis is open on the right and the send button is no longer Stop. Press `Save to Library`. Press `Create report` and wait up to 300 s until the report is open on the right and its header shows neither `Being made` nor `Updating`. Note K from `/conversations/K` and R from `report=R` in the address.
- A second version, made by hand: `curl -s $T/reports/pages/R` (with the headers), note the second block of `kind` `part` as P2 and the `version` as V0; hover P2 on the page (the parts are drawn inside the frame `artifact-frame.html`; hover the frame) and press `Move up` in the bar that shows. The version button shows a newer version; note it as V1.
- "Point away" means hover the title of the report in the header of the panel.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Count the versions; hover the part P2 | The count is 2 (note it as N); the bar shows with `From the analysis` and the buttons `Move up`, `Move down`, `Take out of the report` |
| 2 | Hover the dashed line `Write an opening here, or ask the Assistant to write it`, then press Tab until it has the keyboard focus | In neither case does a button named `Take out of the report` show on the page |
| 3 | Press the version button and pick the row of V0 | The address holds `version=V0`; the line under the header reads `Version V0 of 2` with `Back to version V1`; the page shows both dashed lines with their sentences |
| 4 | Hover each part of the analysis on the page in turn | No outline shows and no button named `Move up`, `Move down` or `Take out of the report` is visible at any moment |
| 5 | Click the dashed line `Write an opening here, or ask the Assistant to write it` and type `VALOFF`; point away; count the versions | No field opened; the page does not show `VALOFF`; the dashed line reads its sentence; the count is N |
| 6 | Press `Back to version V1`; hover P2 | The address has no `version`; the bar shows with its buttons, `Move down` and `Take out of the report` not disabled |
| 7 | Fill the composer with exactly `Write three sentences at the place For decision of this report: the committee should review this every month.` and do not send it yet. Hover P2 so its bar shows. Press the Enter key (the pointer stays on P2). At once run this single `browser_evaluate`: `async () => { const names = ['Move up','Move down','Take out of the report']; const t0 = Date.now(); while (Date.now() - t0 < 240000) { if (document.body.innerText.includes('Updating')) { const off = names.map(n => { const b = document.querySelector('button[aria-label="' + n + '"]'); return b ? (b.disabled \|\| b.getAttribute('aria-disabled') === 'true') : null; }); const before = document.activeElement; const place = [...document.querySelectorAll('*')].filter(e => e.textContent.trim() === 'Write an opening here, or ask the Assistant to write it').pop(); if (place) place.click(); await new Promise(r => setTimeout(r, 300)); return { off, placeFound: !!place, fieldOpened: document.activeElement !== before }; } await new Promise(r => setTimeout(r, 100)); } return 'never updating'; }` | It returns `{ off: [true, true, true], placeFound: true, fieldOpened: false }` |
| 8 | Wait up to 300 s until the send button is no longer Stop and the header no longer says `Updating`. Do not reload. Hover P2 | The bar shows and `Move down` and `Take out of the report` are not disabled |
| 9 | Click the dashed line `Write an opening here, or ask the Assistant to write it` | A field for typing opens where the dashed line was. Click the title of the report in the header without typing: the dashed line is back |
| 10 | Press `Source` in the header of the report, then `Visual` | Source shows text that cannot be typed into, with no bar and no dashed line; Visual brings the page back |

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
