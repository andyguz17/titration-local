# Validation 02 · Confirmation as a pause

Feature: `analysis-assistant` · Epic: `03-client-tools-and-confirmations` · Ticket: `02-confirmation-as-a-pause`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`. `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
pnpm install --frozen-lockfile
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
```

Third command in the background. Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"` and `"configured":true`.

## Preconditions

- Ports 5488 and 3010 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `C` means `{"page":{"path":"/","label":"Home","kind":"home"}}`.
- `U` means `http://localhost:3010/conversations/val-cf`.
- `ASK` means the body `{"text":"Ask me for confirmation of this plan with confirm_plan: say hello. Then do what I decide.","context":'"$C"'}`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests with titles containing `confirm`, `accept`, `reject` and `Not confirmed` |
| 2 | `curl -s http://localhost:3010/capabilities $H` | `agents[0].tools.fixed` contains `confirm_plan`; the `page-explainer` entry's fixed tools do not |
| 3 | `curl -s -N -X POST $U/turns $H -d "$ASK" \| tee /tmp/cf1.txt` | The file has `event: confirm` whose data contains `"plan":` with `hello` and ends with `event: paused` with `"reason":"confirmation"` |
| 4 | `curl -s $U $H` | Latest turn `"status":"waiting"`, `waitingFor.kind` `confirmation`; note turn id `T` and `callId` `K` |
| 5 | `curl -s -N -X POST $U/turns/$T/resume $H -d '{"callId":"'"$K"'","decision":"accept","context":'"$C"'}'` | Starts with `tool.finished` whose data contains `"decision":"accept"`; ends with `done` and `"status":"answered"`; the answer contains `hello` (any case) |
| 6 | `curl -s -N -X POST $U/turns $H -d "$ASK"` then `curl -s -N -X POST $U/turns $H -d '{"text":"no","context":'"$C"'}' \| tee /tmp/cf2.txt` | The second response starts with `tool.finished` containing `"decision":"reject"` and ends with `done`; the answer says nothing changed (contains `nothing` or `not`) |
| 7 | `curl -s $U $H` | No turn has `"text":"no"`; the typed "no" resumed the waiting turn instead of opening a new one, so the latest turn is the original Ask turn, `answered`, with a step `confirm_plan` carrying `"decision":"reject"` and an answer that says nothing changed |
| 8 | `curl -s -N -X POST $U/turns $H -d "$ASK"` then `curl -s -N -X POST $U/turns $H -d '{"text":"what time is it?","context":'"$C"'}'` then `curl -s $U $H` | The second-to-last turn is `"status":"abandoned"` with text containing `Not confirmed`; the last turn is `answered` |
| 9 | Read the assistant terminal output since step 3 | No line contains `say hello` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server
docker rm -f assistant-pg-validate
```
