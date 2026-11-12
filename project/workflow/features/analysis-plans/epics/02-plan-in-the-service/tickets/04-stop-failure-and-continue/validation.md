# Validation 04 · Stop, failure and continue

Feature: `analysis-plans` · Epic: `02-plan-in-the-service` · Ticket: `04-stop-failure-and-continue`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (load it in that terminal from the file `C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt`, e.g. PowerShell `$env:ANTHROPIC_API_KEY = (Get-Content "C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt" -Raw).Trim()`; never print it).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp pnpm --filter @titration/assistant dev
```

Containers: if `docker ps` already shows a container with one of these names on its port, reuse it and skip its `docker run` line; never remove a container you did not start. Last three in the background. Ready when: `curl -s http://localhost:5162/health` answers 200, `curl -s http://localhost:5160/health` answers 200, `curl -s http://localhost:3010/health` has `"mcp":"available"`.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160 and 3010 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `C` means `{"page":{"path":"/","label":"Home","kind":"home"}}`; `U` means `http://localhost:3010/conversations/val-stop`; `W` means `http://localhost:3010/conversations/val-disc`; `F` means `http://localhost:3010/conversations/val-fail`.
- `PLAN` means `{"text":"Propose a plan with confirm_plan with three steps of kind other: step 1 say A; step 2 use ask_person to ask me Tea or coffee? with options Tea and Coffee; step 3 say the choice. After I approve, do the steps calling plan_step for each.","context":'"$C"'}`.
- "Accept the waiting plan of `X`" means: read the latest turn id `T` and `callId` `K` from `curl -s $X $H`, then `curl -s -N -X POST $X/turns/$T/resume $H -d '{"callId":"'"$K"'","decision":"accept","context":'"$C"'}'`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests whose titles contain `stopped`, `disconnected`, `continue`, `restarted` and `plan-not-continuable` |
| 2 | `curl -s -N -X POST $U/turns $H -d "$PLAN"`; accept the waiting plan of `U` | The resume stream ends with `paused` and `"reason":"question"` |
| 3 | `curl -s -i -X POST $U/turns/$T/stop $H` | 202 (the existing stop contract answers 202 Accepted) |
| 4 | `curl -s $U $H` | The turn is `"status":"stopped"`; `plan.reason` is `stopped`; `plan.steps` statuses are `done`, `pending`, `pending` |
| 5 | `curl -s -N -X POST $U/turns/$T/continue $H -d '{"context":'"$C"'}' \| tee /tmp/cont1.txt` | `plan.step` with `"index":2,"status":"asking"`, a `question` event, ends with `paused` reason `question`; no `confirm` event |
| 6 | `curl -s $U $H` | A new latest turn with `"text":"Continue the plan"`, `plan.continuedFrom` equal to `T`, step 1 `done`, step 2 `asking`; note its id `T2` and `callId` `K2` |
| 7 | `curl -s -N -X POST $U/turns/$T2/resume $H -d '{"callId":"'"$K2"'","answer":"Tea","context":'"$C"'}'` | `plan.step` done for 2 and 3; ends `answered` |
| 8 | `curl -s -i -X POST $U/turns/$T2/continue $H -d '{"context":'"$C"'}'` | 409 with `"code":"plan-not-continuable"` |
| 9 | `curl -s -N -X POST $W/turns $H -d '{"text":"Propose a plan with confirm_plan with two steps of kind other: step 1 say A; step 2 call delegate_page_explainer to explain the Home page in 400 words. After I approve do both, calling plan_step for each.","context":'"$C"'}'`; then accept the waiting plan of `W` with `--max-time 4` added to the resume curl | The resume curl exits after 4 seconds |
| 10 | Two seconds later: `curl -s $W $H` | The turn is `stopped`, `plan.reason` `disconnected`, step 1 `done`, step 2 `pending` |
| 11 | `curl -s -N -X POST $F/turns $H -d '{"text":"Propose a plan with confirm_plan with two steps of kind other: step 1 say A; step 2 call titration_get_document with documentId does-not-exist and, when it fails, report plan_step failed with the reason and end. After I approve do the steps.","context":'"$C"'}'`; accept the waiting plan of `F` | The stream has `plan.step` with `"index":2,"status":"failed"` and ends with `done` |
| 12 | `curl -s $F $H` | The turn is `stopped`, `plan.reason` `failed`, step 2 `failed` with a non-empty `line` |
| 13 | `curl -s -N -X POST $F/turns/$T3/continue $H -d '{"context":'"$C"'}'` where `T3` is that turn's id | The stream opens and `plan.step` with `"index":2,"status":"running"` appears (the failed step is retried) |
| 14 | Stop the assistant process while a new plan runs: `curl -s -N -X POST $W/turns $H -d '{"text":"Propose a plan with confirm_plan with one step of kind other: call delegate_page_explainer to explain the Home page in 600 words. After I approve do it.","context":'"$C"'}'`, accept it in the background, kill the assistant process 3 seconds later, start it again with the same command | After `curl -s http://localhost:3010/health` answers 200, `curl -s $W $H` shows the latest turn `stopped` with `plan.reason` `restarted` and a stored line `The Assistant restarted` |
| 15 | `grep -n "2026-10-25" docs/decisions/0018-assistant-contract.md` and `grep -n "plan.step\|continue\|question" docs/decisions/0018-assistant-contract.md` | Both return lines |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
