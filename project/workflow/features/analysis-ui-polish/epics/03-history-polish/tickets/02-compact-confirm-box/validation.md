# Validation 02 · Compact confirmation box: Restore and Deprecate

Feature: `analysis-ui-polish` · Epic: `03-history-polish` · Ticket: `02-compact-confirm-box`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`, in a terminal where `ANTHROPIC_API_KEY` is set. Every shell command carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix; copy it exactly.

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui check
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui test
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui build
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs python3 /home/andres/Helios/titration/.claude/workflow/features/analysis-ui-polish/start_stack.py --detach --log /tmp/analysis-ui-polish-stack.log
```

Ready when: every pnpm command exits 0, `curl -s -o /dev/null -w "%{http_code}" http://localhost:5204` prints `200` and `curl -s http://localhost:3030/health` contains `"database":"available"` (poll every 15 s, up to 3 minutes). No other stack on ports 5204 and 3030.

Browser: the Playwright tools, window 1440 × 900.

Fallback when the Playwright tools cannot start a browser (`Chromium distribution 'chrome' is not found`): drive the page with `node /home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/.playwright-mcp/ui.mjs <steps.json>` (write step files under `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/.playwright-mcp/steps/`). Steps are a JSON list of objects with `do`: `goto` (url), `click` (role+name or selector, nth), `fill` (role/selector + text), `press` (key), `waitText` (text), `waitGone`, `wait` (ms), `text` (selector), `count` (selector), `body` (find), `snapshot` (selector), `attr` (role/selector + attr), `eval` (js expression string returning JSON), `resize` (width, height), `reload`, `url`. `eval` is the equivalent of `browser_evaluate`; `click` by role+name of `browser_click`; `press` of `browser_press_key`; `waitText` of `browser_wait_for`. The viewport is already 1440 × 900. Each run is a fresh browser: put the whole sequence of one ticket in one steps file and read the log.

## Preconditions

- The analysis `tests-pending-at-discharge` exists with at least one saved version and is published (the seed). If History shows no version row, save one first: Editor › Save version › message `polish precondition`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/history`, click the first version row below `Working copy`, wait for the button `Restore` | The version detail with `Open read-only` and `Restore` |
| 2 | Click `Restore` | A box titled `Restore version …?` with `Cancel` and `Restore` inside it; no button `Open read-only` on the page |
| 3 | `browser_evaluate`: `box = document.querySelector('[data-slot="confirm-box"]')`; `b = box.getBoundingClientRect()`; `btns = [...box.querySelectorAll('button')].map(x => x.getBoundingClientRect())`; `h2 = document.querySelector('h2')`; return `{width: b.width, inside: btns.every(r => r.right <= b.right + 1 && r.left >= b.left - 1), rightAligned: Math.max(...btns.map(r => r.right)) > b.right - 40, belowHead: b.top >= h2.getBoundingClientRect().bottom, openReadOnly: !![...document.querySelectorAll('a,button')].find(x => x.textContent.trim() === 'Open read-only')}` | `width` ≤ 520, `inside` true, `rightAligned` true, `belowHead` true, `openReadOnly` false |
| 4 | Click `Cancel` | The box is gone; `Open read-only` (a link) and `Restore` (a button) are back: `[...document.querySelectorAll('a,button')].map(x => x.textContent.trim())` contains both |
| 5 | Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/publish`, wait for the text `Deprecate this analysis` | The Publish page |
| 6 | Click `Deprecate this analysis` | A box titled `Deprecate this analysis?` with `Cancel` and `Deprecate` |
| 7 | `browser_evaluate`: `box = document.querySelector('[data-slot="confirm-box"]')`; `line = [...document.querySelectorAll('button')].find(x => x.textContent.trim().startsWith('Publish'))`; `confirm = [...box.querySelectorAll('button')].find(x => x.textContent.trim() === 'Deprecate')`; return `{width: box.getBoundingClientRect().width, gap: box.getBoundingClientRect().top - line.getBoundingClientRect().bottom, tone: box.getAttribute('data-tone'), confirmBg: getComputedStyle(confirm).backgroundColor, boxBorder: getComputedStyle(box).borderTopColor}` | `width` ≤ 520, `gap` ≥ 26, `tone` `danger`, `confirmBg` equals `boxBorder` or both are a red (`r` component > 150 and > `g` + `b`) |
| 8 | Click `Cancel` | The box is gone; the page is unchanged |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs aspire stop --apphost /home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/apphost/apphost.cs
```
