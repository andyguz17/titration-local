# Validation 07 · Retire the sample commands

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Ticket: `07-retire-sample-commands`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`. `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Last two in the background. Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"`; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5488, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test` | Both exit 0 |
| 2 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `proposal` and `Answers here` |
| 3 | `pnpm --filter @titration/apphost check` | Exit 0 |
| 4 | `curl -s "http://localhost:3010/catalog?page=home" $H` | The commands list has exactly one entry, `"name":"explain"` |
| 5 | `grep -rn "SAMPLE_COMMANDS\|propose-sample\|do-sample" services/assistant/src services/assistant/test services/assistant/README.md apps/web/src apphost` | Prints nothing |
| 6 | Open http://localhost:5184; press Control+j; click "New conversation"; type `/`; take a snapshot | The listbox `Commands` shows the group `Answers here` with `/explain` and no other group |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both dev servers
docker rm -f assistant-pg-validate
```
