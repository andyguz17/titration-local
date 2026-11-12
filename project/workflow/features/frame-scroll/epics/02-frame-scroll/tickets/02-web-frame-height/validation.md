# Validation 02 · The Shell gives the height; pages scroll inside their regions

Feature: `frame-scroll` · Epic: `02-frame-scroll` · Ticket: `02-web-frame-height`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/frame-scroll`. The Assistant key is in the environment variable `ANTHROPIC_API_KEY` or, failing that, the main checkout's `apphost/apphost.cs`; `start_stack.py` reads it itself; never print it.

Every shell command in this file starts with `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs` (Node 26, pnpm 12, .NET 10, Aspire CLI, Python, certificate trust); `source` and `$VAR` are refused inside a worktree session.

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm install --frozen-lockfile
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui build
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/titration build
python3 /home/andres/Helios/titration/.claude/workflow/features/frame-scroll/start_stack.py --detach --log /tmp/frame-scroll-stack.log
```

If the stack is already up (`GET http://localhost:5194` answers 200 and `curl -s http://localhost:3020/health` contains `"database":"available"`), it was started by the orchestrator for this feature: skip the three build commands and the start command. Otherwise the last command starts `aspire run` in `apphost/` with the Assistant enabled, detached, reading the key from the environment itself. The titration build writes the untracked `services/titration/openapi/titration.json` that the web `generate` step needs. Ready when: `GET http://localhost:5194` answers 200 and `curl -s http://localhost:3020/health` contains `"database":"available"` (up to 3 minutes). If another stack already holds ports 5194 or 3020, stop and report `blocked: ports in use`.

Browser: the `Editor`/`Document`/`Runs`/`History` tabs have role `tab`. The Playwright tools (`browser_navigate`, `browser_click`, `browser_type`, `browser_press_key`, `browser_resize`, `browser_evaluate`, `browser_wait_for`), window 1440 × 900. If the Playwright tools are unavailable, drive the same steps with `node /home/andres/Helios/titration/.claude/workflow/features/frame-scroll/ui.mjs <steps.json>` (JSON steps, one object per step with a `do` key: `goto` {url}, `click` {selector | role+name, nth}, `fill` {selector, text}, `press` {selector, key}, `waitText` {text, timeout}, `eval` {js} prints `EVAL <json result>`, `resize` {width, height}, `url`, `text`, `count`, `snapshot`, `attr`, `reload`; `click` on `.cm-content` then `press` Control+a then `fill` replaces the editor text). "Evaluate" means `browser_evaluate` with the given expression; the expectation is its result.

## Preconditions

- The first analysis listed at http://localhost:5194/analyses has at least one block and at least one view under its Data tab (the seeded data does; if the list is empty, report `blocked: no analysis`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check` then the same prefix with `pnpm --filter @titration/web test` (from the worktree root, BEFORE the stack start; a single red run under load is retried once with `--maxWorkers=4` appended) | Both exit 0 |
| 2 | Navigate to http://localhost:5194/analyses; click the first analysis link `a[href^="/analyses/"]:not([href="/analyses/new"])` (the analyses are in the main table; the list region of this landing holds the folders); then click the `Editor` tab in the views line | The URL ends with `/editor`; the list region shows the segmented control `Blocks` / `Data` |
| 3 | Click `Data`; Evaluate `document.querySelector('[data-slot="list-detail-list"]').querySelectorAll('a, button')[2]?.textContent` (the first view after the two segmented buttons); note the first word as `V`; click `Blocks` | A non-empty name `V` |
| 4 | Click the first block in the list; click `Add block after`; click the menu item `Query` | A new block is selected; its head reads `2 · Query` (or the next number) |
| 5 | Click `Show code`; click inside `.cm-content`; press `Control+a`; type `SELECT a.* FROM V a, V b LIMIT 80` with `V` replaced by the name from step 3; click `Run block`; wait for the text `80 rows` (up to 90 s) | The block head shows `Unsaved changes`; the data line reads `80 rows` |
| 6 | Evaluate `document.scrollingElement.scrollHeight - document.scrollingElement.clientHeight` | `0` |
| 7 | Evaluate `(() => { const c = document.querySelector('[data-slot="list-detail-body"] [data-slot="table-container"]'); c.scrollTop = c.scrollHeight; return [c.scrollHeight > c.clientHeight, getComputedStyle(c).overflowY]; })()` | `[true, "auto"]` |
| 8 | Evaluate `(() => { const r = (s) => document.querySelector(s).getBoundingClientRect(); const h = window.innerHeight; const inView = (b) => b.top >= 0 && b.bottom <= h; return [inView(r('[data-slot="page-head"]')), inView(r('[data-slot="list-detail-list"]')), inView(r('[data-slot="table-foot"]')), getComputedStyle(document.querySelector('[data-slot="list-detail-body"] [data-slot="table-header"]')).position, inView(r('[data-slot="list-detail-body"] [data-slot="table-header"]'))]; })()` | `[true, true, true, "sticky", true]` |
| 9 | Evaluate `[...document.querySelectorAll('button')].filter(b => /^Run block$|^Add block after|^Remove from document$|^Add to document$/.test(b.textContent.trim())).every(b => { const r = b.getBoundingClientRect(); return r.top >= 0 && r.bottom <= window.innerHeight; })` | `true` |
| 10 | Evaluate `[...document.querySelectorAll('nav[aria-label="Previous and next block"] a, nav[aria-label="Previous and next block"] button')].every(e => e.getBoundingClientRect().bottom <= window.innerHeight)` | `true` |
| 11 | Evaluate `(() => { const cm = document.querySelector('.cm-editor').getBoundingClientRect().top; const c = document.querySelector('[data-slot="list-detail-body"] [data-slot="table-container"]'); c.scrollTop = 0; const t0 = document.querySelector('.cm-editor').getBoundingClientRect().top; c.scrollTop = c.scrollHeight; const t1 = document.querySelector('.cm-editor').getBoundingClientRect().top; return [cm === t0, t0 === t1, document.scrollingElement.scrollTop]; })()` | `[true, true, 0]` |
| 12 | Resize the window to 1440 × 500; Evaluate `(() => { const l = document.querySelector('[data-slot="list-detail-list"]'); return [getComputedStyle(l).overflowY, l.getBoundingClientRect().bottom <= window.innerHeight, document.scrollingElement.scrollHeight - document.scrollingElement.clientHeight]; })()` | `["auto", true, 0]` |
| 13 | Resize back to 1440 × 900; click the `Document` tab; Evaluate `(() => { const sc = [...document.querySelectorAll('[data-slot="sidebar-inset"] *')].filter(e => getComputedStyle(e).overflowY === 'auto' && e.scrollHeight > e.clientHeight); sc.forEach(e => e.scrollTop = e.scrollHeight); const h = document.querySelector('[data-slot="page-head"]').getBoundingClientRect(); return [sc.length >= 1, h.top >= 0 && h.bottom <= window.innerHeight, document.scrollingElement.scrollHeight - document.scrollingElement.clientHeight]; })()` | `[true, true, 0]` |
| 14 | Click the `Runs` tab, then Evaluate the same expression as step 13; click the `History` tab, Evaluate it again | Both: second and third values `true` and `0` (the first may be `false` when the lists are short) |
| 15 | Navigate to http://localhost:5194/data/sources; the first source is selected on landing (URL gains `?source=…`; the list items are buttons, click the first one if no source is selected); Evaluate `[document.scrollingElement.scrollHeight - document.scrollingElement.clientHeight, getComputedStyle(document.querySelector('[data-slot="list-detail-list"]')).overflowY, getComputedStyle(document.querySelector('[data-slot="list-detail-body"]')).overflowY, document.querySelector('[data-slot="page-head"]').getBoundingClientRect().top >= 0]` | `[0, "auto", "auto", true]` |
| 16 | Navigate to http://localhost:5194/; Evaluate `(() => { const inset = document.querySelector('[data-slot="sidebar-inset"]'); const pc = [...inset.children].find(e => getComputedStyle(e).overflowY === 'auto'); return [pc !== undefined, document.scrollingElement.scrollHeight - document.scrollingElement.clientHeight, document.querySelector('header') !== null && document.querySelector('header').getBoundingClientRect().top === 0]; })()` | `[true, 0, true]` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Leave the stack running for the next validation of this feature. The orchestrator stops it at the end with `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet aspire stop --apphost /home/andres/Helios/titration/.claude/worktrees/frame-scroll/apphost`.
