# Validation 01 · The prompts store and the run endpoint

Feature: `analysis-versions` · Epic: `05-ai-summary-of-changes` · Ticket: `01-prompts-store-and-run-endpoint`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the environment (inherit it; never print it).

```sh
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
pnpm install --frozen-lockfile
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
```

Ready when: `curl -s http://localhost:3010/health` answers 200 with `"model":{"configured":true}` and `"database":"available"`.

## Preconditions

- Docker Desktop with Linux containers; ports 5488 and 3010 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "Content-Type: application/json"`; `P` means `http://localhost:3010/prompts/version-change-summary/run`.
- `BODY` is `{"input":{"analysis":"Pending by Weekday","blocks":[{"blockId":"b1","type":"query","title":"Pending tests","change":"changed","facts":["Code changed · +1 −0 lines"],"diff":[{"kind":"same","text":"select encounter_id, discharge_ts from v_pending_at_discharge"},{"kind":"added","text":"-- grouped by week"}]}]}}`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -i -X POST $H -d "$BODY" $P` | 200; the body has `output`, `model` starting `claude-haiku`, `usage.inputTokens` > 0, `usage.outputTokens` > 0, `durationMs` > 0 |
| 2 | Take `output` from step 1 and parse it as JSON (`jq -r .output \| jq .`) | An object `{"blocks":[{"blockId":"b1","summary":"…"}]}` whose `summary` is a non-empty string of at most 140 characters |
| 3 | `curl -s -i -X POST $H -d "$BODY" http://localhost:3010/prompts/nope/run` | 404 `"code":"prompt_not_found"` |
| 4 | `curl -s -i -X POST $H -d '{}' $P` | 400 `"code":"invalid_body"` |
| 5 | `curl -s -i -X POST -H "Content-Type: application/json" -d "$BODY" $P` (no organization header) | 400 `"code":"missing_header"` |
| 6 | Look at the Assistant's terminal output | A JSON line with `"event":"assistant.prompt_run"` (or the field the other `assistant.*` lines use for their name) per call of steps 1 and 3 to 5 that has `promptId`, `model`, `inputTokens`, `outputTokens`, `durationMs`, `outcome`, and none of the words `grouped by week` or `Pending tests` |
| 7 | Stop the Assistant; start it again with `ANTHROPIC_API_KEY=` (empty) and the same `PORT` and `ASSISTANT_DATABASE_URL`; `curl -s -i -X POST $H -d "$BODY" $P` | 503 `"code":"assistant_unavailable"`. Then stop it and start it again with the key inherited |
| 8 | `docker stop assistant-pg-validate`; wait 20 seconds; `curl -s -i -X POST $H -d "$BODY" $P` | 503 `"code":"prompt_store_unavailable"`. Then `docker start assistant-pg-validate` |
| 9 | `grep -n "/prompts/{id}/run" services/assistant/README.md` and `grep -n "prompts" services/assistant/README.md \| head -3` | At least one match each |
| 10 | `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f assistant-pg-validate
```
