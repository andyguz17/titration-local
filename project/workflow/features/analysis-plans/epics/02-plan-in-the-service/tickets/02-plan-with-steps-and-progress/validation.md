# Validation 02 Â· Plan with steps and progress

Feature: `analysis-plans` Â· Epic: `02-plan-in-the-service` Â· Ticket: `02-plan-with-steps-and-progress`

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
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `C` means `{"page":{"path":"/","label":"Home","kind":"home"}}`; `CA` means `{"page":{"path":"/analyses/pending-by-weekday/editor","label":"Pending by weekday","kind":"analysis-editor"},"item":{"id":"pending-by-weekday","kind":"analysis","label":"Pending by weekday"}}`; `U` means `http://localhost:3010/conversations/val-plan`; `UA` means `http://localhost:3010/conversations/val-plan-a`.
- `ASK` means the body `{"text":"Propose a plan with confirm_plan with name Demo and exactly three steps of kind other: say A, say B, say C. After I approve, do each step by saying the letter, calling plan_step running and done for each.","context":'"$C"'}`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests whose titles contain `steps`, `plan_step` and `Condense` |
| 2 | `curl -s http://localhost:3010/capabilities $H` | `assistant` fixed tools contain `confirm_plan` and `plan_step`; `page-explainer` and `block-author` contain neither |
| 3 | `curl -s -N -X POST $U/turns $H -d "$ASK" \| tee /tmp/plan1.txt` | `event: confirm` whose data has `"name":"Demo"` and `"steps"` with three entries, each with `"kind":"other"`; ends with `event: paused` and `"reason":"confirmation"` |
| 4 | `curl -s $U $H` | Latest turn `"status":"waiting"`, `waitingFor.steps` of length 3; note turn id `T` and `callId` `K` |
| 5 | `curl -s -N -X POST $U/turns/$T/resume $H -d '{"callId":"'"$K"'","decision":"accept","context":'"$C"'}' \| tee /tmp/plan2.txt` | `event: plan.step` lines with `"index":1,"status":"running"`, `"index":1,"status":"done"`, then the same for 2 and 3, in that order; ends with `done` and `"status":"answered"` |
| 6 | `curl -s $U $H` | The turn has `"plan"` with `"name":"Demo"`, `"approvedAt"` set, three steps all `"status":"done"` each with a non-empty `"line"` |
| 7 | `curl -s -N -X POST $UA/turns $H -d '{"text":"Propose a plan with confirm_plan with name Renamed demo and one step of kind other: say done. After I approve, rename first, then do the step.","context":'"$CA"'}'`; read `T2` and `K2` from `curl -s $UA $H`; `curl -s -N -X POST $UA/turns/$T2/resume $H -d '{"callId":"'"$K2"'","decision":"accept","context":'"$CA"'}' \| tee /tmp/plan3.txt` | In `/tmp/plan3.txt` a `tool.started` with `"name":"titration_update_analysis"` appears before the first `plan.step`; a `tool.finished` line contains `Renamed to Renamed demo`; ends `answered` |
| 8 | `curl -s http://localhost:5162/analyses/pending-by-weekday $H` | `"title":"Renamed demo"` |
| 9 | Start `curl -s -N -X POST $U/turns $H -d '{"text":"Propose a plan with confirm_plan with two steps of kind other: step 1 say A; step 2 call delegate_page_explainer to explain the Home page in 400 words. After I approve do both, calling plan_step for each.","context":'"$C"'}'`; accept it as in steps 4 and 5 but in the background (`&`); 4 seconds after the resume starts, `curl -s $U $H` | The turn's `plan.steps[0].status` is `done` and `plan.steps[1].status` is `running` |
| 10 | Wait for the background resume to end; `curl -s $U $H` | Both steps `done`; turn `answered` |
| 11 | Read the assistant terminal output since step 3 | Lines with `plan_step` carry index and status; no line contains `say A` or `Demo` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
