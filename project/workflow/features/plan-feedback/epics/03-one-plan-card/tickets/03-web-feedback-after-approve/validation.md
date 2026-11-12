# Validation 03 · Feedback the moment a Plan is approved

Feature: `plan-feedback` · Epic: `03-one-plan-card` · Ticket: `03-web-feedback-after-approve`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same stack as validation `02-trace-line/02` (worktree `/home/andres/Helios/titration/.claude/worktrees/plan-feedback`, `aspire run -- --Assistant:Enabled=true --Parameters:anthropic-api-key "$ANTHROPIC_API_KEY"` in `apphost`; key from the terminal's environment, never printed).

Ready when: `GET http://localhost:5174` answers 200 and `curl -s http://localhost:3000/health` contains `"mcp":"available"`.

Every shell command here carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix (Node 26, pnpm 12, .NET 10, Aspire CLI, Python 3.12); copy it exactly, `source` and `$PATH` are refused inside a worktree session. If the stack of validation `02-trace-line/02` is already up (`http://localhost:5174` answers 200 and `http://localhost:3000/health` contains `"mcp":"available"`), reuse it and do not start another.

## Preconditions

- Browser 1440 × 900. "Wait" means until the composer shows `Send` (up to 180 s).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test` (worktree root) | Exit 0; passing tests whose names contain `Starting step` |
| 2 | Open the Editor of the first analysis, `Ask`; type `Propose a plan with confirm_plan named Demo with exactly three steps of kind other: say A, say B, say C. After I approve, do each step by saying the letter, calling plan_step running and done for each.`; when the card appears, click `Approve plan` and take a snapshot immediately (under 1 s) | Step 1 of the card has a spinner; the footer contains `0 of 3 done`; under the card a status line with a spinner reads `Starting step 1…`; the card has no `Reject` or `Approve plan` button |
| 3 | Wait | Three checks, `3 of 3 done`, no spinner |
| 4 | Type `Propose a plan with confirm_plan with two steps of kind other: step 1 say A; step 2 call delegate_page_explainer to explain the Editor page in 500 words. After I approve do both with plan_step.`; click `Approve plan`; when step 2 spins click the composer's Stop; then click `Continue` and take a snapshot immediately (under 1 s) | Step 2 has a spinner; the status line under the card reads `Starting step 2…` |
| 5 | Wait | `2 of 2 done` |
| 6 | Open http://localhost:5174/analyses/new, `Describe it to the Assistant`, type `Which units discharge patients with tests still pending? Keep it to two query steps.`, `Draft the analysis`; when the card appears click `Approve plan`; take a snapshot every second for 10 s | Every snapshot shows a spinner in the card or in the line under it; none shows the text `Stopped`; at least one shows `Opening` or `Starting step 1…` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the aspire run (Ctrl+C in its terminal)
```
