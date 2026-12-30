# Validation 01 · The studio label

Feature: `report-studio-page` · Epic: `04-studio-frame` · Ticket: `01-studio-label`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`. Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/report-studio-page`.

## Preconditions

- The browser window is 1440 px wide and 900 px high.
- A conversation K with a saved analysis A and a report R, made through the product: open `http://localhost:5974`, send (Enter once) `Analyse tests pending at discharge: four numbers, a chart by week and a table of the tests most often pending.` and wait, up to 300 s, until the composer's send button is no longer Stop and the panel named `Analysis` is on the right (if the Assistant offers options first, choose the first one and wait again). Note A from `analysis=A` in the address. Press `Save to Library`, then `Create report`, and wait, up to 180 s, until the panel named `Report` is on the right and the address holds `report=`. Note K from `/conversations/K` and R from `report=R`.
- Send messages with Enter once; never click the send button while a turn runs (it is Stop).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In the worktree run `pnpm --filter @helios/ui test`, then `pnpm --filter @helios/ui check` | Both exit 0 |
| 2 | Open `http://localhost:5974/conversations/K?report=R` and wait for the panel named `Report` | The top bar shows the conversation's title and the text `Report studio` |
| 3 | Evaluate `(() => { const l = [...document.querySelectorAll('header *')].find(e => e.childElementCount === 0 && e.textContent.trim() === 'Report studio'); const t = document.querySelector('header h1'); const a = l.getBoundingClientRect(), b = t.getBoundingClientRect(); const s = getComputedStyle(l); return { sameLine: (a.top + a.bottom) / 2 > b.top && (a.top + a.bottom) / 2 < b.bottom, after: a.left > b.left, weight: s.fontWeight, size: parseFloat(s.fontSize), titleSize: parseFloat(getComputedStyle(t).fontSize), radius: s.borderTopLeftRadius, fill: s.backgroundColor, text: s.color }; })()` | `sameLine` true; `after` true; `weight` is `600` or more; `size` smaller than `titleSize`; `radius` is `4px`; `fill` is an opaque dark colour and `text` a light one (light theme) |
| 4 | Press `Dark theme` in the top bar and evaluate the same | `fill` is now a light colour and `text` a dark one; the label is still there. Press `Light theme` |
| 5 | Press `Close` in the report's header | No panel named `Report`; the address has no `report`; the top bar shows the conversation's title and no text `Report studio` |
| 6 | In the conversation press the row of the report (its line reads `Report`) | The panel named `Report` is on the right and the top bar shows `Report studio` again |
| 7 | Press `Back to the analysis` in the report's header | The panel named `Analysis` is on the right; the top bar shows no `Report studio` |
| 8 | Open `http://localhost:5974/conversations/K` | Nothing on the right; the top bar shows the conversation's title and no `Report studio` |
| 9 | Open `http://localhost:5974/conversations` | The top bar shows no `Report studio` |
| 10 | Open `http://localhost:5974/conversations/K?report=R`, resize the window to 520 px wide and 900 px high, and evaluate `(() => { const l = [...document.querySelectorAll('header *')].find(e => e.childElementCount === 0 && e.textContent.trim() === 'Report studio'); const t = document.querySelector('header h1'); const h = document.querySelector('header').getBoundingClientRect(); const a = l.getBoundingClientRect(), b = t.getBoundingClientRect(); const tool = document.querySelector('[data-slot=theme-toggle-light]').getBoundingClientRect(); const cut = [t, ...t.querySelectorAll('*')].some(e => e.scrollWidth > e.clientWidth); return { cut, whole: l.scrollWidth <= l.clientWidth && a.width > 0 && a.left >= h.left && a.right <= tool.left, sameLine: (a.top + a.bottom) / 2 > b.top && (a.top + a.bottom) / 2 < b.bottom, text: l.textContent.trim() }; })()` | `cut` true (the title ends with an ellipsis); `whole` true (the label is not cut and stands before the tools); `sameLine` true; `text` is `Report studio`. Resize back to 1440 × 900 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/R
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/analyses/A
curl -s -X POST -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -d '{"ids":["K"]}' http://localhost:5974/api/assistant/conversations/delete
```

R, A and K written out.
