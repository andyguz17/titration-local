# Validation 01 · A stand-alone Question before the Plan

Feature: `conversation-order-and-scroll` · Epic: `02-question-in-order` · Ticket: `01-question-before-plan`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Every shell command here carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix (Node 26, pnpm 12, .NET 10, Aspire CLI); copy it exactly, `source` and `$PATH` are refused inside a worktree session. Worktree: `/home/andres/Helios/titration/.claude/worktrees/conversation-order-and-scroll`.

```sh
cd /home/andres/Helios/titration/.claude/worktrees/conversation-order-and-scroll
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs python3 /home/andres/Helios/titration/.claude/workflow/features/conversation-order-and-scroll/start_stack.py
```

The last command runs in the background and needs `ANTHROPIC_API_KEY` in the environment (never print it). If a stack is already up (`http://localhost:5184` answers 200 and `http://localhost:3010/health` contains `"mcp":"available"`), reuse it and do not start another.

Ready when: `GET http://localhost:5184` answers 200 and `curl -s http://localhost:3010/health` contains `"mcp":"available"`.

If the stack came up on a fresh HFS volume (profile answers 503 `hfs_unavailable`), load the Northgate data first: `pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out` then `pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5180 --organization northgate-health` (same `env` prefix). A Plan with steps needs the data profile, which reads HFS.

## Preconditions

- The Playwright MCP is unavailable on this box (it asks for Google Chrome, which is not installed). The browser steps run through the driver `.playwright-mcp/ui.mjs` of the worktree (Chromium from `packages/ui`), with the step files already written under `.playwright-mcp/steps/`. Run each driver command from the worktree root exactly as written and judge the printed `SNAPSHOT` (aria tree, top to bottom = order in the dock), `COUNT` and `ATTR` lines. A `STEP FAILED` line is a failure of that step.
- Each driver run opens http://localhost:5184/analyses at 1440 × 900, opens the first analysis of the table, clicks `Ask` (a fresh Conversation) and types the prompt of the step into the composer.
- A "spinner" is `svg[data-slot=spinner]`; the driver counts them inside `aside[aria-label=Assistant]`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | The two `pnpm` setup commands | Both exit 0; passing tests whose names contain `before the Plan` and `last element` (or equivalent wording naming the stand-alone question order) |
| 2 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/usr/local/bin:/usr/bin:/bin" node .playwright-mcp/ui.mjs .playwright-mcp/steps/q1.json 2>&1 \| tee /tmp/coas-q1.log` (runs steps 2, 3 and 4 in one Conversation; up to 6 min). Read the `STEP2` block | In the `STEP2` snapshot, top to bottom inside the tabpanel: the sent prompt, a line reading `Waiting for your answer`, then a card headed `Question` with `Keep observation discharges?` and the buttons `Keep them in` and `Leave them out`; after the buttons nothing else of the turn (no `Approve plan`, no `Worked for`, no status text) before the composer; `STEP2 spinners: 0`; `STEP2 composer placeholder: Waiting for your answer` |
| 3 | Same log, the `STEP3` block | `Keep observation discharges?` appears above the `Approve plan` button; a trace line reading `Worked for` appears above `Keep observation discharges?`; `STEP3 spinners: 0` |
| 4 | Same log, the `STEP4` block | `STEP4 occurrences of the question text: 1`; in the snapshot `Keep observation discharges?` appears above the Plan card footer `1 of 1 done`; below the Plan card only a trace line (`Worked for …`) and, when present, the closing answer; no `Keep observation discharges?` under the card; `STEP4 spinners: 0` |
| 5 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/usr/local/bin:/usr/bin:/bin" node .playwright-mcp/ui.mjs .playwright-mcp/steps/q2.json 2>&1 \| tee /tmp/coas-q2.log` (a new Conversation; the driver clicks `Approve plan` itself; up to 5 min). Read the `STEP5` block | The buttons `Keep them in` and `Leave them out` are inside the Plan card under step 2 (after the step 1 text, before the card footer); the card footer ends `waiting for your answer`; `STEP5 spinners: 0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# leave the stack running for the next validation of this epic; the last one stops it
```
