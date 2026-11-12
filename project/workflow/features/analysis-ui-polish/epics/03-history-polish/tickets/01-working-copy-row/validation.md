# Validation 01 · The Working copy row fits its label

Feature: `analysis-ui-polish` · Epic: `03-history-polish` · Ticket: `01-working-copy-row`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`, in a terminal where `ANTHROPIC_API_KEY` is set. Every shell command carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix; copy it exactly.

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web exec vitest run --reporter=verbose src/pages/analyses/HistorySegment.test.tsx
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui build
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs python3 /home/andres/Helios/titration/.claude/workflow/features/analysis-ui-polish/start_stack.py --detach --log /tmp/analysis-ui-polish-stack.log
```

Ready when: `check` exits 0, the vitest output contains `✓` for `the working copy row has a lead before its label`, `curl -s -o /dev/null -w "%{http_code}" http://localhost:5204` prints `200` and `curl -s http://localhost:3030/health` contains `"database":"available"` (poll every 15 s, up to 3 minutes). No other stack on ports 5204 and 3030.

Browser: the Playwright tools, window 1440 × 900.

Fallback when the Playwright tools cannot start a browser (`Chromium distribution 'chrome' is not found`): drive the page with `node /home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/.playwright-mcp/ui.mjs <steps.json>` (write step files under `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/.playwright-mcp/steps/`). Steps are a JSON list of objects with `do`: `goto` (url), `click` (role+name or selector, nth), `fill` (role/selector + text), `press` (key), `waitText` (text), `waitGone`, `wait` (ms), `text` (selector), `count` (selector), `body` (find), `snapshot` (selector), `attr` (role/selector + attr), `eval` (js expression string returning JSON), `resize` (width, height), `reload`, `url`. `eval` is the equivalent of `browser_evaluate`; `click` by role+name of `browser_click`; `press` of `browser_press_key`; `waitText` of `browser_wait_for`. The viewport is already 1440 × 900. Each run is a fresh browser: put the whole sequence of one ticket in one steps file and read the log.

## Preconditions

- The analysis `tests-pending-at-discharge` exists (the seed).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/history`, wait for the text `Working copy` | The versions list with `Working copy` as its first row |
| 2 | `browser_evaluate`: find the element whose own text is exactly `Working copy` (`kind`), its row (`row = kind.closest('a, button')`), the row's title element (the element whose text starts with `No unsaved changes` or `Unsaved changes` inside the row) and the first child of the row; return `{kindHeight: kind.getBoundingClientRect().height, overlap: !(kind.getBoundingClientRect().bottom <= title.getBoundingClientRect().top \|\| kind.getBoundingClientRect().right <= title.getBoundingClientRect().left), leadFirst: row.firstElementChild !== kind && !!row.firstElementChild.querySelector('svg')}` | `kindHeight` ≤ 16, `overlap` false, `leadFirst` true |
| 3 | Click the theme toggle in the topbar (the button whose label mentions the dark theme), repeat step 2 | Same expectations |
| 4 | Click the theme toggle back | Light theme |
| 5 | `browser_evaluate`: for the second row of the versions list return `{leadHasIcon: !!row.firstElementChild.querySelector('svg'), kind: row.children[1].textContent.trim()}` | `leadHasIcon` true; `kind` is a version number such as `0.1` or `1.0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs aspire stop --apphost /home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/apphost/apphost.cs
```
