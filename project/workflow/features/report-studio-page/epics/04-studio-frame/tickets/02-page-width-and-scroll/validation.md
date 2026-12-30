# Validation 02 · Page width and scroll

Feature: `report-studio-page` · Epic: `04-studio-frame` · Ticket: `02-page-width-and-scroll`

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
- The page of paper is the `article` inside the panel named `Report`; "its scroll container" is the nearest element around it whose vertical overflow is `auto` or `scroll` (the scripts below find it).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In the worktree run `pnpm --filter @helios/ui test` | Exit 0 |
| 2 | Open `http://localhost:5974/conversations/K?report=R` and wait until the page of paper shows the report's title | The panel named `Report` shows the page |
| 3 | Evaluate `(() => { const art = document.querySelector('[aria-label="Report"] article'); let c = art.parentElement; while (c && !['auto', 'scroll'].includes(getComputedStyle(c).overflowY)) c = c.parentElement; const a = art.getBoundingClientRect(), b = c.getBoundingClientRect(); return { width: Math.round(a.width), left: Math.round(a.left - b.left - c.clientLeft), right: Math.round(b.left + c.clientLeft + c.clientWidth - a.right), room: c.clientWidth }; })()` | `width` is `760` when `room` is 808 or more, and never more than `760`; `left` and `right` differ by 1 at most |
| 4 | Read the panel named `Report` beside the page of paper | Nothing stands at the left or the right of the page: no list, no column of parts |
| 5 | Evaluate `({ doc: document.documentElement.scrollHeight, win: window.innerHeight, scrollY: window.scrollY })` | `doc` is not greater than `win` (900); `scrollY` is `0` |
| 6 | Evaluate `(() => { const art = document.querySelector('[aria-label="Report"] article'); let c = art.parentElement; while (c && !['auto', 'scroll'].includes(getComputedStyle(c).overflowY)) c = c.parentElement; const s = getComputedStyle(c); return { longer: c.scrollHeight > c.clientHeight, bar: s.scrollbarWidth, inside: c.getBoundingClientRect().bottom <= window.innerHeight }; })()` | `longer` true; `bar` is `thin`; `inside` true |
| 7 | Evaluate `(() => { const art = document.querySelector('[aria-label="Report"] article'); let c = art.parentElement; while (c && !['auto', 'scroll'].includes(getComputedStyle(c).overflowY)) c = c.parentElement; const y = (e) => Math.round(e.getBoundingClientRect().top); const pos = () => [y(document.querySelector('header')), y(document.querySelector('[data-slot=artifact-panel-head]')), y(document.querySelector('[data-slot=version-line]')), y(document.querySelector('[data-slot=composer]'))]; const before = pos(); c.scrollTop = 200; const after = pos(); return { before, after, top: c.scrollTop, scrollY: window.scrollY }; })()` | `top` is `200`; `before` and `after` are equal (the top bar, the report's header, the version line and the composer did not move); `scrollY` is `0` |
| 8 | Evaluate `(() => { const art = document.querySelector('[aria-label="Report"] article'); let c = art.parentElement; while (c && !['auto', 'scroll'].includes(getComputedStyle(c).overflowY)) c = c.parentElement; const t = document.querySelector('[aria-label="Conversation"]'); const all = [t, ...t.querySelectorAll('*')]; const v = all.find(e => ['auto', 'scroll'].includes(getComputedStyle(e).overflowY) && !e.contains(c)); const was = c.scrollTop; if (v) v.scrollTop = 50; return { own: Boolean(v), report: c.scrollTop === was }; })()` | `own` true (the conversation has a scroll of its own); `report` true (scrolling the conversation did not move the report) |
| 9 | Press `Source` in the report's header, then `Visual` | Both views show inside the panel; evaluating step 5 again gives the same result |
| 10 | Resize the window to 1100 px wide and evaluate step 3 again | `width` is not more than `760` and not more than `room`; `left` and `right` differ by 1 at most. Resize back to 1440 × 900 |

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
