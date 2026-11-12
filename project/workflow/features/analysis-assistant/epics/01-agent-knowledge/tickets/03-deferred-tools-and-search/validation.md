# Validation 03 · Deferred tools and search

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Ticket: `03-deferred-tools-and-search`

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
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests with titles containing `search_tools`, `discover` and `fixed` |
| 2 | `curl -s http://localhost:3010/capabilities $H` | `tools` contains `{"name":"search_tools","source":"local","readOnly":true,"exposure":"fixed"}` (key order may differ) |
| 3 | `curl -s -N -X POST http://localhost:3010/conversations/val-search/turns $H -d '{"text":"Which tools do you have about versions? Search before answering.","context":{"page":{"path":"/","label":"Home","kind":"home"}}}' \| tee /tmp/val-search.txt` | Ends with `event: done` and `"status":"answered"`; the file has `event: tool.started` whose `data:` contains `"name":"search_tools"` and a `tool.finished` with `"name":"search_tools"`; the answer names at least one `titration_` versions tool (the MCP is configured, so the search finds matches) |
| 4 | Read the assistant terminal output since step 3 | The first `assistant.model` line of that turn has `toolCount` less than 6 and `tools` containing `search_tools` |
| 5 | `grep -c "discover" services/assistant/src/conversation/tools/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server
docker rm -f assistant-pg-validate
```
