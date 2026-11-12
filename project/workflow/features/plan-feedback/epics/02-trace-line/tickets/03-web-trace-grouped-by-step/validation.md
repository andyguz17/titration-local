# Validation 03 · The trace grouped by Plan step

Feature: `plan-feedback` · Epic: `02-trace-line` · Ticket: `03-web-trace-grouped-by-step`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same stack as validation `02-trace-line/02` (worktree `/home/andres/Helios/titration/.claude/worktrees/plan-feedback`, `aspire run -- --Assistant:Enabled=true --Parameters:anthropic-api-key "$ANTHROPIC_API_KEY"` in `apphost`, key from the terminal's environment, never printed).

Ready when: `GET http://localhost:5174` answers 200 and `curl -s http://localhost:3000/health` contains `"mcp":"available"`.

Every shell command here carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix (Node 26, pnpm 12, .NET 10, Aspire CLI, Python 3.12); copy it exactly, `source` and `$PATH` are refused inside a worktree session. If the stack of validation `02-trace-line/02` is already up (`http://localhost:5174` answers 200 and `http://localhost:3000/health` contains `"mcp":"available"`), reuse it and do not start another.

## Preconditions

- Browser 1440 × 900 on the Editor of the first analysis, a Conversation opened with `Ask`. "Wait" means until the composer shows `Send` (up to 180 s).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test` (worktree root) | Exit 0; passing tests whose names contain `group` or `Step` |
| 2 | Type `Propose a plan with confirm_plan named Demo with exactly three steps of kind other: say A, say B, say C. After I approve, do each step like this: call plan_step running, read the plan document named Demo, say the letter, call plan_step done. Never skip the read.`; when the card appears click `Approve plan`; within 5 s click the status line under the card and keep it open | Right after Approve the line may read `Starting step 1…` with nothing inside (that is ticket 03/03, not a failure); within 60 s the opened block shows a header starting with `Step 1 ·` with a `Read Demo …` line under it, and the head reads `Working · step N of 3` while the turn works. A group exists only for a step that ran a tool, so the prompt makes every step read the document |
| 3 | Keep it open; wait | The block shows headers `Step 1 ·`, `Step 2 ·`, `Step 3 ·` in that order, each with at least one `Read Demo …` line; no line reads `plan_step`; the head reads `Worked for N s · k steps` with no spinner. If the Assistant skipped the read in a step (no line, hence no header for it), repeat the step once in a new Conversation before failing |
| 4 | Reload the page; reopen the Conversation from `All conversations`; click the line under the Plan card | The same three headers appear in order; the head reads `Worked for N s · k steps` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the aspire run (Ctrl+C in its terminal)
```
