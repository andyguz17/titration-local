# Validation 01 · Charts draw at one CSS pixel per unit

Feature: `analysis-ui-polish` · Epic: `04-chart-scale` · Ticket: `01-chart-at-page-scale`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`, in a terminal where `ANTHROPIC_API_KEY` is set. Every shell command carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix; copy it exactly.

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui check
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui exec vitest run --reporter=verbose src/components/chart
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui test
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs FIDELITY_BROWSER=chromium pnpm --filter @helios/ui fidelity -- --all
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui build
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs python3 /home/andres/Helios/titration/.claude/workflow/features/analysis-ui-polish/start_stack.py --detach --log /tmp/analysis-ui-polish-stack.log
```

Ready when: every pnpm command exits 0 (fidelity: exit 0, or failures limited to `home/Home-Dark` and `transforms/Main`), the chart vitest output contains `✓` for `draws at the measured width with the recipe height`, `axis labels keep their font size at any width` and `falls back to the recipe width without layout`, `curl -s -o /dev/null -w "%{http_code}" http://localhost:5204` prints `200` and `curl -s http://localhost:3030/health` contains `"database":"available"` (poll every 15 s, up to 3 minutes). No other stack on ports 5204 and 3030.

Browser: the Playwright tools, window 1440 × 900.

Fallback when the Playwright tools cannot start a browser (`Chromium distribution 'chrome' is not found`): drive the page with `node /home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/.playwright-mcp/ui.mjs <steps.json>` (write step files under `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/.playwright-mcp/steps/`). Steps are a JSON list of objects with `do`: `goto` (url), `click` (role+name or selector, nth), `fill` (role/selector + text), `press` (key), `waitText` (text), `waitGone`, `wait` (ms), `text` (selector), `count` (selector), `body` (find), `snapshot` (selector), `attr` (role/selector + attr), `eval` (js expression string returning JSON), `resize` (width, height), `reload`, `url`. `eval` is the equivalent of `browser_evaluate`; `click` by role+name of `browser_click`; `press` of `browser_press_key`; `waitText` of `browser_wait_for`. The viewport is already 1440 × 900. Each run is a fresh browser: put the whole sequence of one ticket in one steps file and read the log.

## Preconditions

- The analysis `tests-pending-at-discharge` has a finished run so the Document shows the chart `Weekly pending rate`. If the Document shows no chart, open the Editor, press `Run` in the head and wait until the chart block has a result (up to 5 minutes), then continue.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/document`, wait for the text `Weekly pending rate` | The Document with the chart section |
| 2 | `browser_evaluate`: `svg = [...document.querySelectorAll('svg')].find(s => s.querySelector('text') && s.getBoundingClientRect().width > 300)`; `box = svg.parentElement.getBoundingClientRect()`; `texts = [...svg.querySelectorAll('text')].map(t => getComputedStyle(t).fontSize)`; return `{w: svg.getAttribute('width'), h: svg.getAttribute('height'), vb: svg.getAttribute('viewBox'), rect: svg.getBoundingClientRect().width, container: box.width, sizes: [...new Set(texts)]}` | `h` is `200`; `w` equals `rect` rounded and `container` ± 1; `vb` is `0 0 <w> 200`; `sizes` contains only `10px` and `11px` |
| 3 | Resize the browser window to 1100 × 900, wait 1 s, repeat step 2 | `w` smaller than in step 2 and equal to the new `container` ± 1; `sizes` still only `10px` and `11px` |
| 4 | Resize back to 1440 × 900. Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/editor`, click the block row `Weekly pending rate`, wait for the chart | The chart block detail |
| 5 | Repeat the evaluation of step 2 | Same expectations as step 2 |
| 6 | Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/runs`, click the first run row, wait for the text `Outputs`, then click the output button `weekly-pending-rate` (run outputs are named by their id, not by the block title) and wait for the chart | The run detail with the chart output |
| 7 | Repeat the evaluation of step 2 | Same expectations as step 2 |
| 8 | `git status --short apps/web \| wc -l` (the uncommitted changes of this ticket; earlier epics of this branch already touched `apps/web`) | `0` (or the number the implementer's report states, with its reason) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs aspire stop --apphost /home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/apphost/apphost.cs
```
