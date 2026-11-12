# Validation 01 · Plan card

Feature: `analysis-plans` · Epic: `04-plan-in-the-page` · Ticket: `01-plan-card`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (load it in that terminal from the file `C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt`, e.g. PowerShell `$env:ANTHROPIC_API_KEY = (Get-Content "C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt" -Raw).Trim()`; never print it).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp pnpm --filter @titration/assistant dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Containers: if `docker ps` already shows a container with one of these names on its port, reuse it and skip its `docker run` line; never remove a container you did not start. Last four in the background. Ready when: `curl -s http://localhost:5162/health` answers 200, `curl -s http://localhost:3010/health` has `"mcp":"available"`, `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160, 3010 and 5184 free. Browser 1440 × 900.
- Requests are typed in a Conversation of the dock opened with `Ask` in the head on http://localhost:5184/analyses/pending-by-weekday/editor, then Enter. "Wait" means until the composer shows `Send` again (up to 180 s).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test` | All exit 0; passing web tests whose names contain `Plan card`, `Superseded`, `Stopped` and `Continue` |
| 2 | `pnpm --filter @helios/ui fidelity -- --all` | Exit 0. Two known failures predate this feature and also fail on `main`: `home/Home-Dark` dark ~0.69% and `transforms/Main` light ~1.77%; they do not count. Any other failing comparison is a FAIL. |
| 3 | Type `Propose a plan with confirm_plan named Demo with exactly three steps of kind other: say A, say B, say C. After I approve, do each step by saying the letter, calling plan_step running and done for each.` | Within 90 s a card with `Name: Demo`, three step lines, buttons `Reject` and `Approve plan`; no `Pause`, no `Stop` inside the card; the composer placeholder reads `Waiting for your answer` |
| 4 | Click `Approve plan`; wait | The card's footer contains `Plan approved` followed by a time and ends with `3 of 3 done`; each step has a short line under its title; the composer shows `Send` |
| 5 | Type `Propose a plan with confirm_plan with two steps of kind other: say X, say Y. Wait for my approval.`; when the card appears, type `change step 2 to say Z` and press Enter; wait for the new card | The first card reads `Superseded` and has no buttons; the second card lists a step whose title contains `Z` and has `Reject` and `Approve plan` |
| 6 | Click `Reject` on the second card; wait | The second card reads `Rejected` |
| 7 | Type `Propose a plan with confirm_plan with two steps of kind other: step 1 say A; step 2 call delegate_page_explainer to explain the Editor page in 500 words. After I approve do both with plan_step.`; click `Approve plan`; when the second step shows as running (within 15 s), click the composer's Stop (the square in place of Send) | The card ends with `Stopped after step 1 of 2 · stopped`, step 1 keeps its line, a `Continue` button shows; the composer shows `Send` |
| 8 | Click `Continue`; wait | A new card appears with the same two steps, step 1 already done, step 2 running then done; its footer ends `2 of 2 done` |
| 9 | Type `Propose a plan with confirm_plan with one step of kind commentary: add a commentary block at the end with titration_add_block. After I approve do it with plan_step and select the block.`; click `Approve plan`; wait | The Editor shows a new last block and it is the selected one; the step title in the card is a link |
| 10 | Click the first block in the Editor, then click the step title link in the card | The new last block is selected again |
| 11 | `curl -s http://localhost:3010/conversations -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"` and open the Conversation used above | The turn of step 7 is `stopped` with `plan.reason` `stopped`; the turn of step 8 has `plan.continuedFrom` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the four servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
