# Validation 02 · Block outputs use the virtual rows

Feature: `frame-scroll` · Epic: `03-rows-virtualized` · Ticket: `02-web-block-output`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same as validation `02-frame-scroll/02-web-frame-height`: run in `/home/andres/Helios/titration/.claude/worktrees/frame-scroll`, every shell command with the literal prefix `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. If the stack is up (`GET http://localhost:5194` answers 200 and `curl -s http://localhost:3020/health` contains `"database":"available"`), reuse it. Otherwise run the four Setup commands of that validation (install, build `@helios/ui`, build `@titration/titration`, `start_stack.py --detach --log /tmp/frame-scroll-stack.log`). The web dev server rebuilds the library on change; if the Editor does not reflect the ticket, rerun `pnpm --filter @helios/ui build` with the prefix.

Ready when: `GET http://localhost:5194` answers 200 and `/health` contains `"database":"available"`. If ports 5194 or 3020 are held by another stack, report `blocked: ports in use`.

Browser: Playwright tools, window 1440 × 900 (fallback: `ui.mjs` in this feature folder). "Evaluate" means `browser_evaluate` with the expression; the expectation is its result.

## Preconditions

- The first analysis at http://localhost:5194/analyses has a block and a view under Data (same as validation 02/02).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check` then, same prefix, `pnpm --filter @titration/web exec vitest run --reporter=verbose src/pages/analyses/AnalysisBlocks.test.tsx 2>&1 \| grep -i "showing the first\|2,000\|2000\|fewer"` (run before starting the stack when it is not up; retry once with `--maxWorkers=4` on a red run under load) | `check` exits 0; the grep shows passing (`✓`) tests including `showing the first` and one with 2,000 rows |
| 2 | Navigate to http://localhost:5194/analyses; click the first analysis link `a[href^="/analyses/"]:not([href="/analyses/new"])` (in the main table, not the folder list); click `Editor`; click `Data`; Evaluate `document.querySelector('[data-slot="list-detail-list"]').querySelectorAll('a, button')[2]?.textContent` and keep its first word as `V`; click `Blocks` | A non-empty `V` |
| 3 | If a block named `Query` from validation 02/02 exists, click it; otherwise click the first block, `Add block after`, `Query`. Click `Show code`; click `.cm-content`; press `Control+a`; type `SELECT a.* FROM V a, V b LIMIT 3000`; note the time; click `Run block`; wait for the text `3,000 rows` (up to 120 s) | The data line reads `3,000 rows` and nothing reads `showing the first` |
| 4 | Click `Hide code` and note how long until `Show code` is on screen (use `browser_wait_for` with text `Show code`, time 2 s) | `Show code` appears within 2 s (the page is responsive) |
| 5 | Evaluate `document.querySelectorAll('[data-slot="list-detail-body"] [data-slot="table-body"] tr').length` | A number below `100` |
| 6 | Evaluate `(() => { const c = document.querySelector('[data-slot="list-detail-body"] [data-slot="table-container"]'); c.scrollTop = c.scrollHeight; return c.scrollHeight > c.clientHeight * 10; })()` then wait 1 s and Evaluate `(() => { const c = document.querySelector('[data-slot="list-detail-body"] [data-slot="table-container"]'); const rows = [...c.querySelectorAll('[data-slot="table-body"] tr')]; const h = document.querySelector('[data-slot="list-detail-body"] [data-slot="table-header"]').getBoundingClientRect(); const cr = c.getBoundingClientRect(); return [rows.length < 100, Math.abs(c.scrollTop + c.clientHeight - c.scrollHeight) < 2, h.top >= cr.top - 1 && h.top <= cr.top + 1, document.scrollingElement.scrollHeight - document.scrollingElement.clientHeight]; })()` | First: `true`; second: `[true, true, true, 0]` |
| 7 | Evaluate `document.querySelector('[data-slot="table-foot"]').textContent.includes('3,000 rows') && !document.body.innerText.includes('showing the first')` | `true` |
| 8 | Click `Show code`; click `.cm-content`; press `Control+a`; type `SELECT a.* FROM V a LIMIT 12`; click `Run block`; wait for the text `12 rows` (up to 60 s); Evaluate `(() => { const c = document.querySelector('[data-slot="list-detail-body"] [data-slot="table-container"]'); const rows = c.querySelectorAll('[data-slot="table-body"] tr'); const last = rows[rows.length - 1].getBoundingClientRect().bottom; const table = c.querySelector('table').getBoundingClientRect().bottom; return [rows.length, Math.abs(last - table) < 2]; })()` | `[12, true]` |
| 9 | Repeat step 3's code with `LIMIT 3000`, `Run block`, wait for `3,000 rows`; if the block head shows `Add to document`, click it; click the `Document` tab; Evaluate `(() => { const bodies = [...document.querySelectorAll('[data-slot="table-body"]')]; const counts = bodies.map(b => b.querySelectorAll('tr').length); return [counts.length >= 1, counts.every(n => n < 100), document.scrollingElement.scrollHeight - document.scrollingElement.clientHeight]; })()` | `[true, true, 0]` |
| 10 | Click the `Runs` tab; click the first run in the list; Evaluate `[...document.querySelectorAll('[data-slot="table-body"]')].every(b => b.querySelectorAll('tr').length < 100)` | `true` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Leave the stack running for the next validation of this feature.
