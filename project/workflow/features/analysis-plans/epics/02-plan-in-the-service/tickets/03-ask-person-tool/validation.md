# Validation 03 · Ask person tool

Feature: `analysis-plans` · Epic: `02-plan-in-the-service` · Ticket: `03-ask-person-tool`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`. `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (load it in that terminal from the file `C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt`, e.g. PowerShell `$env:ANTHROPIC_API_KEY = (Get-Content "C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt" -Raw).Trim()`; never print it).

```sh
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
pnpm install --frozen-lockfile
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
```

Containers: if `docker ps` already shows a container with one of these names on its port, reuse it and skip its `docker run` line; never remove a container you did not start. Last command in the background. Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"` and `"configured":true`.

## Preconditions

- Ports 5488 and 3010 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `C` means `{"page":{"path":"/","label":"Home","kind":"home"}}`; `U` means `http://localhost:3010/conversations/val-ask`; `V` means `http://localhost:3010/conversations/val-ask-plan`.
- `ASK` means `{"text":"Use ask_person to ask me: Tea or coffee? with options Tea and Coffee. Then answer with one sentence that repeats my choice.","context":'"$C"'}`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests whose titles contain `ask_person`, `question` and `asking` |
| 2 | `curl -s http://localhost:3010/capabilities $H` | `assistant` fixed tools contain `ask_person`; no other agent does |
| 3 | `curl -s -N -X POST $U/turns $H -d "$ASK" \| tee /tmp/ask1.txt` | `event: question` whose data has `"options":["Tea","Coffee"]` and a `"question"` containing `Tea`; ends with `event: paused` and `"reason":"question"` |
| 4 | `curl -s $U $H` | Latest turn `"status":"waiting"`, `waitingFor.kind` `question`, `waitingFor.options` of length 2; note turn id `T` and `callId` `K` |
| 5 | `curl -s -i -X POST $U/turns/$T/resume $H -d '{"callId":"'"$K"'","answer":"","context":'"$C"'}'` | 400; `curl -s $U $H` still shows the turn `waiting` |
| 6 | `curl -s -N -X POST $U/turns/$T/resume $H -d '{"callId":"'"$K"'","answer":"Tea","context":'"$C"'}'` | Starts with `tool.finished` whose data contains `"answer":"Tea"`; ends with `done` and `"status":"answered"`; the answer contains `Tea` |
| 7 | `curl -s -N -X POST $U/turns $H -d "$ASK"` then `curl -s -N -X POST $U/turns $H -d '{"text":"Coffee, please","context":'"$C"'}' \| tee /tmp/ask2.txt` | The second response starts with `tool.finished` containing `"answer":"Coffee, please"` and ends with `done`; the answer contains `Coffee` |
| 8 | `curl -s $U $H` | No turn has `"text":"Coffee, please"`; the latest turn is the second Ask turn, `answered` |
| 9 | `curl -s -N -X POST $V/turns $H -d '{"text":"Propose a plan with confirm_plan with three steps of kind other: step 1 say A; step 2 use ask_person to ask me Tea or coffee? with options Tea and Coffee; step 3 say the choice. After I approve, do the steps calling plan_step for each.","context":'"$C"'}'`; read `T2` and `K2` from `curl -s $V $H`; `curl -s -N -X POST $V/turns/$T2/resume $H -d '{"callId":"'"$K2"'","decision":"accept","context":'"$C"'}' \| tee /tmp/ask3.txt` | `/tmp/ask3.txt` has `plan.step` with `"index":1,"status":"done"`, then `plan.step` with `"index":2,"status":"asking"`, then `question`, and ends with `paused` reason `question` |
| 10 | `curl -s $V $H` | `plan.steps[1].status` is `asking`; note the new `callId` `K3` |
| 11 | `curl -s -N -X POST $V/turns/$T2/resume $H -d '{"callId":"'"$K3"'","answer":"Tea","context":'"$C"'}'` | `plan.step` with `"index":2,"status":"done"` and `"index":3,"status":"done"`; ends `answered` |
| 12 | Read the assistant terminal output since step 3 | Lines with `ask_person` exist; no line contains `Tea or coffee` or `Coffee, please` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server
docker rm -f assistant-pg-validate
```
