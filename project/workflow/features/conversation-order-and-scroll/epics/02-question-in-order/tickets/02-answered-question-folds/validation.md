# Validation 02 · The answered Question folds into the Conversation

Feature: `conversation-order-and-scroll` · Epic: `02-question-in-order` · Ticket: `02-answered-question-folds`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same stack and the same literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix as validation `02-question-in-order/01-question-before-plan` (worktree `/home/andres/Helios/titration/.claude/worktrees/conversation-order-and-scroll`, `start_stack.py` in the feature folder, key from the environment, never printed). If the stack is already up (`http://localhost:5184` answers 200 and `http://localhost:3010/health` contains `"mcp":"available"`), reuse it.

```sh
cd /home/andres/Helios/titration/.claude/worktrees/conversation-order-and-scroll
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui build
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test
```

Ready when: the build and the test command exit 0 (the web of the running stack imports `@helios/ui` from its `dist`, so the build makes the ticket's UI change visible) and the stack answers as above.

If the stack came up on a fresh HFS volume (profile answers 503 `hfs_unavailable`), load the Northgate data first: `pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out` then `pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5180 --organization northgate-health` (same `env` prefix). A Plan with steps needs the data profile, which reads HFS.

## Preconditions

- The Playwright MCP is unavailable on this box (it asks for Google Chrome, which is not installed). The browser steps run through the driver `.playwright-mcp/ui.mjs` of the worktree (Chromium from `packages/ui`), with the step files already written under `.playwright-mcp/steps/`. Run each driver command from the worktree root exactly as written and judge the printed `SNAPSHOT` (aria tree, top to bottom = order in the dock) and `COUNT` lines. A `STEP FAILED` line is a failure of that step, except where a step says it may be absent.
- Each driver run opens http://localhost:5184/analyses at 1440 × 900, opens the first analysis of the table, clicks `Ask` (a fresh Conversation) and types the prompt of the step into the composer.
- "Same element kind as the person's question": the aria snapshot shows the answer line at the same level and with the same role as the sent question of the turn (the `COUNT … data-slot=assistant-question` line is informative only).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | The `pnpm` setup commands | Both exit 0; among the passing tests one whose name contains `folds` and one whose name contains `stopped unanswered` |
| 2 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/usr/local/bin:/usr/bin:/bin" node .playwright-mcp/ui.mjs .playwright-mcp/steps/r1.json 2>&1 \| tee /tmp/coas-r1.log` (runs steps 2, 3 and 4 in one Conversation: it asks, answers `Keep them in`, waits for the Plan, then approves; up to 6 min). Read the `STEP2` block | In the `STEP2` snapshot `Keep observation discharges?` is shown once as plain text (no `Question` head, no card around it) and `STEP2 occurrences of the question text: 1`; `Keep them in` is shown once and is not a button; `STEP2 occurrences of Answered:: 0`; the Plan card with `Reject` and `Approve plan` is below the two lines |
| 3 | Same log, the line `STEP3 choice buttons` | `0` |
| 4 | Same log, the `STEP4` block | The two lines (question, answer) stay above the Plan card; under the card only the trace line and, when present, the closing answer; `STEP4 occurrences of Answered:: 0` |
| 5 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/usr/local/bin:/usr/bin:/bin" pnpm --filter @titration/web exec vitest run src/shell/AssistantQuestionView.test.tsx --reporter=verbose -t "unanswered" 2>&1 \| tail -30` — the live stack cannot reach this state: while a stand-alone Question waits the composer shows no `Stop`, and a reload resumes the waiting turn (checked 2026-11-05 with `.playwright-mcp/steps/r2.json`), so the turn status `stopped` without an answer is proved by the unit tests of acceptance 3 | Two tests run and pass (exit 0): `draws the question as a paragraph without buttons when the turn stopped unanswered` and `keeps the failure line and the question paragraph when the turn failed unanswered` |
| 6 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/usr/local/bin:/usr/bin:/bin" node .playwright-mcp/ui.mjs .playwright-mcp/steps/r3.json 2>&1 \| tee /tmp/coas-r3.log` (two-step Plan, the driver approves it and answers `Keep them in`; up to 5 min). Read the `STEP6` block | Under step 2 inside the Plan card the line `Answered: Keep them in` is shown (`STEP6 occurrences of Answered: Keep them in: 1`), unchanged behaviour |
| 7 | `grep -c "stand-alone Question\|where it was asked" apps/web/README.md` (worktree root) | at least `1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the aspire run started by start_stack.py (Ctrl+C in its terminal), unless another session shares it
```
