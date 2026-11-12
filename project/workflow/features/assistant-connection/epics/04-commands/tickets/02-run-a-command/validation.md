# Validation 02 · Run a command

Feature: `assistant-connection` · Epic: `04-commands` · Ticket: `02-run-a-command`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_SAMPLE_COMMANDS=true ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
```

Third in the background, `ANTHROPIC_API_KEY` exported. Ready when: `curl -s http://localhost:3010/health` contains `"database":"available"` and `"configured":true`.

Headers `H`: `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `V` is the same with `X-User-Role: viewer`.

## Preconditions

- The database is empty.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test` | Both exit 0 |
| 2 | `ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant ASSISTANT_SAMPLE_COMMANDS=true pnpm --filter @titration/assistant test:e2e --reporter=verbose` | Exit 0; passing tests whose titles contain `explain`, `propose-sample`, `do-sample`, `command_not_allowed` and `command_not_found` |
| 3 | `curl -s -N -X POST http://localhost:3010/conversations/cmd-1/turns $H -d '{"text":"/explain the pending rate in one sentence","context":{"page":{"path":"/","label":"Home"}},"command":{"name":"explain"}}'` | Contains `event: command` with `data:` containing `"policy":"answers"`; at least one `event: text`; ends with `event: done` and `"status":"answered"`; no `event: proposal`, no `event: sources` |
| 4 | `curl -s -N -X POST http://localhost:3010/conversations/cmd-2/turns $H -d '{"text":"/propose-sample add a note","context":{"page":{"path":"/","label":"Home"}},"command":{"name":"propose-sample"}}'` | Contains `event: command` with `"policy":"proposes"`, `event: proposal` with `"title":"Add a note below the chart"`, ends with `event: done` |
| 5 | `curl -s -N -X POST http://localhost:3010/conversations/cmd-3/turns $H -d '{"text":"/do-sample list what needs attention","context":{"page":{"path":"/","label":"Home"}},"command":{"name":"do-sample"}}'` | Contains `event: command` with `"policy":"does"`, `event: tool.started` with `"label":"the de-identified sample"`, `event: tool.finished` with a `durationMs` ≥ 900, `event: text` whose data mentions `Riverside`, `event: sources` with `"dataMode":"de-identified sample"` and `"dataAsOf":"2026-10-06T04:12:00Z"`, ends with `event: done` |
| 6 | `curl -s http://localhost:3010/conversations/cmd-3 $H` | The turn has `"command":{"name":"do-sample","policy":"does"}`, one entry in `steps`, and `sources` with the object of step 5 |
| 7 | `curl -s -w "\n%{http_code}" -X POST http://localhost:3010/conversations/cmd-4/turns $V -d '{"text":"/do-sample x","context":{"page":{"path":"/","label":"Home"}},"command":{"name":"do-sample"}}'` | `403`; body contains `"code":"command_not_allowed"` |
| 8 | `curl -s -w "\n%{http_code}" -X POST http://localhost:3010/conversations/cmd-5/turns $H -d '{"text":"/nothing","context":{"page":{"path":"/","label":"Home"}},"command":{"name":"nothing"}}'` | `404`; body contains `"code":"command_not_found"` |
| 9 | Read the service terminal since step 3 | Three `assistant.turn` lines with `"command":"explain"`, `"command":"propose-sample"`, `"command":"do-sample"`; none contains the words `pending rate` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the background service
docker rm -f titration-validate-pg
```
