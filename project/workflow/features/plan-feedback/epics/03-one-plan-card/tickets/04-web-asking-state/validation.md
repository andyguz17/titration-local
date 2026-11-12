# Validation 04 · The asking state

Feature: `plan-feedback` · Epic: `03-one-plan-card` · Ticket: `04-web-asking-state`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same stack as validation `02-trace-line/02` (worktree `/home/andres/Helios/titration/.claude/worktrees/plan-feedback`, `aspire run -- --Assistant:Enabled=true --Parameters:anthropic-api-key "$ANTHROPIC_API_KEY"` in `apphost`; key from the terminal's environment, never printed).

Ready when: `GET http://localhost:5174` answers 200 and `curl -s http://localhost:3000/health` contains `"mcp":"available"`.

Every shell command here carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix (Node 26, pnpm 12, .NET 10, Aspire CLI, Python 3.12); copy it exactly, `source` and `$PATH` are refused inside a worktree session. If the stack of validation `02-trace-line/02` is already up (`http://localhost:5174` answers 200 and `http://localhost:3000/health` contains `"mcp":"available"`), reuse it and do not start another.

## Preconditions

- Browser 1440 × 900 on the Editor of the first analysis, a Conversation opened with `Ask`. "Wait" means until the composer shows `Send` (up to 180 s).
- A "spinner" is the element `svg[data-slot=spinner]` (count them with `document.querySelectorAll('aside[aria-label=Assistant] svg[data-slot=spinner]').length`); aria snapshots do not show it, nor the check and triangle glyphs (judge those by the step texts `Done:` and `Waiting for your answer:`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test` (worktree root) | Exit 0; passing tests whose names contain `waiting for your answer` |
| 2 | Type `Propose a plan with confirm_plan with two steps of kind other: step 1 say A; step 2 ask me with ask_person "Keep observation discharges?" with options "Keep them in" and "Leave them out", then say the answer. After I approve do both with plan_step.`; click `Approve plan`; wait until the question with two buttons appears (up to 60 s); take a snapshot | In the card: step 1 with a check, step 2 with a triangle and the question with buttons `Keep them in` and `Leave them out`; the footer ends `waiting for your answer`; under the card the status line reads `Waiting for your answer`; the dock contains no spinner; the composer shows `Send` and its placeholder reads `Waiting for your answer` |
| 3 | Click `Keep them in`; take a snapshot within 1 s | Step 2 shows a spinner; the footer no longer contains `waiting for your answer`; the status line under the card has a spinner |
| 4 | Wait | `2 of 2 done`, two checks, no spinner |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the aspire run (Ctrl+C in its terminal)
```
