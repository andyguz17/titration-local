# Validation 02 · One card per Plan

Feature: `plan-feedback` · Epic: `03-one-plan-card` · Ticket: `02-web-one-card-per-plan`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same stack as validation `02-trace-line/02` (worktree `/home/andres/Helios/titration/.claude/worktrees/plan-feedback`, `aspire run -- --Assistant:Enabled=true --Parameters:anthropic-api-key "$ANTHROPIC_API_KEY"` in `apphost`; key from the terminal's environment, never printed).

Ready when: `GET http://localhost:5174` answers 200 and `curl -s http://localhost:3000/health` contains `"mcp":"available"`.

Every shell command here carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix (Node 26, pnpm 12, .NET 10, Aspire CLI, Python 3.12); copy it exactly, `source` and `$PATH` are refused inside a worktree session. If the stack of validation `02-trace-line/02` is already up (`http://localhost:5174` answers 200 and `http://localhost:3000/health` contains `"mcp":"available"`), reuse it and do not start another.

## Preconditions

- Browser 1440 × 900. "Wait" means until the composer shows `Send` (up to 180 s). A "Plan card" is the block in the Conversation whose header reads `Plan`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test` (worktree root) | Exit 0; passing tests whose names contain `one card`, `continued` or `hand-over` |
| 2 | Open the Editor of the first analysis, `Ask`; type `Propose a plan with confirm_plan with two steps of kind other: step 1 say A; step 2 call delegate_page_explainer to explain the Editor page in 500 words. After I approve do both with plan_step.`; click `Approve plan`; when step 2 shows a spinner (within 20 s) click the composer's Stop | One Plan card; its footer reads `Stopped after step 1 of 2 · stopped` with a `Continue` button; step 1 keeps its check; the composer shows `Send`; no separate line reading `Stopped` under the card |
| 3 | Click `Continue`; take a snapshot within 3 s | Still exactly one Plan card in the Conversation; step 2 shows a spinner; no text `Continue the plan` anywhere |
| 4 | Wait | The same single card ends `2 of 2 done`; no `Continue` button |
| 5 | `curl -s http://localhost:3000/conversations -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`, find the Conversation, then `GET http://localhost:3000/conversations/<id>` with the same headers | Two turns with a `plan`: one with `"reason":"stopped"`, one with `"continuedFrom"` equal to the first one's id |
| 6 | Open http://localhost:5174/analyses/new, choose `Describe it to the Assistant`, type `Which units discharge patients with tests still pending? Keep it to two query steps.`, press `Draft the analysis`; when the Plan card appears click `Approve plan`; take a snapshot every 3 s for 30 s | The URL changes to the new analysis's Editor; the Conversation shows exactly one Plan card at every snapshot; no text `Stopped`, no `Continue the plan` |
| 7 | Wait; reload the page; if the panel opens an empty `New conversation`, open `All conversations` and click the Conversation of step 6 (it is listed under `Elsewhere`: its page is New analysis, a service behaviour outside this ticket) | One Plan card, footer ending `N of N done` (N the number of steps); still no second card |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the aspire run (Ctrl+C in its terminal)
```
