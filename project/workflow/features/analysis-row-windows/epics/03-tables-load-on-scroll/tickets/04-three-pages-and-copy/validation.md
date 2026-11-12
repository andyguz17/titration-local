# Validation 04 · Editor, Document and Runs detail load rows on scroll and say what the table holds

Feature: `analysis-row-windows` · Epic: `03-tables-load-on-scroll` · Ticket: `04-three-pages-and-copy`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator builds @helios/ui and starts the stack with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-row-windows`.

## Preconditions

Run the shell lines in one shell.

- `H="-H X-Organization-Id:northgate-health -H X-User-Id:validator -H Content-Type:application/json"`, `A=http://localhost:5362/analyses/tests-pending-at-discharge`, `B=tests-pending-at-discharge-b2`.
- `launch() { curl -s -X POST $H -H "Idempotency-Key: arw-$(date +%s%N)" -d '{"blockId":"'$B'","blocks":[{"id":"'$B'","code":"with recursive n(i) as (select 1 union all select i+1 from n where i < '$1') select i, i*2 as doubled from n"}]}' $A/runs | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])"; }` (if the service answers 400 to that body, send only `{"blocks":[...]}`).
- `RUN=$(launch 5000)`; poll `curl -s $H $A/runs/$RUN` every 5 seconds for up to 3 minutes until block `$B` has ended `ok`.
- Browser snippets, each run with one `browser_evaluate`:
  - SCROLL(f): `() => { const t = document.querySelector('table'); let e = t; while (e && !(e.scrollHeight > e.clientHeight + 50 && getComputedStyle(e).overflowY !== 'visible')) e = e.parentElement; e.scrollTop = e.scrollHeight * f; return Math.round(e.scrollTop); }` with `f` replaced by the number given in the step.
  - BREAK: `() => { window.__f = window.fetch; window.fetch = (u, o) => String(u.url || u).includes('/rows') ? Promise.reject(new TypeError('offline')) : window.__f(u, o); return 'broken'; }`
  - MEND: `() => { window.fetch = window.__f; return 'mended'; }`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/analyses/tests-pending-at-discharge` and select block 2 in the list (the Query block) | Under the table the line reads `5,000 rows`; the first row shows `1` |
| 2 | `browser_network_requests` | No request whose address contains `/rows` |
| 3 | `browser_evaluate`: `() => document.querySelectorAll('table tbody tr').length` | Less than `200` |
| 4 | SCROLL(0.5); then `browser_wait_for` text `2,501` or, if it does not appear in 10 seconds, take a snapshot | A row with a number between 2,400 and 2,700 is visible; the line under the table reads `5,000 rows` |
| 5 | `browser_network_requests` | Exactly one or two requests containing `/runs/` and `/rows?offset=` with `limit=500`; all answered 200 |
| 6 | SCROLL(1); wait for the text `5,000` | The last row shows `5,000` and `10,000` |
| 7 | Reload the page, select block 2, run BREAK, then SCROLL(0.5); wait for the text `Some rows could not be loaded.` | The line under the table reads `5,000 rows · Some rows could not be loaded.` followed by a `Try again` button; the rows in view show no numbers |
| 8 | Run MEND; click `Try again`; wait for the text `Some rows could not be loaded.` to be gone | Rows with numbers between 2,400 and 2,700 are visible; the line reads `5,000 rows` with no button |
| 9 | In the Editor click "Add to document" on block 2 (the seeded block is "Not in document"; do not save), then switch the view to Document (the views line of the analysis) and find the table of block 2; SCROLL is not needed | Under that table the line reads `5,000 rows`; its first row shows `1` |
| 10 | Open `http://localhost:5374/analyses/tests-pending-at-discharge/runs/RUN` with RUN replaced by the id from the preconditions; select the table output of block 2; SCROLL(1) twice (the last window lengthens the table); wait for the text `5,000` | The line reads `5,000 rows`; the last row shows `5000`; `browser_network_requests` lists a `/rows` request whose address contains that run id |
| 11 | In the shell: `BIG=$(launch 100500)`; poll until block `$B` has ended `ok` (up to 5 minutes). Reload `http://localhost:5374/analyses/tests-pending-at-discharge` and select block 2 | The line under the table reads `More than 100,000 rows · showing the first 100,000`; the row of block 2 in the block list reads `More than 100,000 rows` |
| 12 | In the worktree: `env PATH=/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin pnpm --filter @titration/web exec vitest run src/pages/analyses 2>&1 \| grep -E 'Tests\|Test Files\|FAIL' \| tail -4` | Nothing failed; no `FAIL` line |
| 13 | In the worktree: `grep -rn 'Loading rows…\|Some rows could not be loaded\.\|More than ' apps/web/src/pages/analyses --include=*.tsx --include=*.ts -l \| grep -v test \| wc -l` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X POST $H -H "Idempotency-Key: arw-restore-$(date +%s%N)" -d '{}' $A/runs   # the seeded code runs again and becomes the latest result
```
