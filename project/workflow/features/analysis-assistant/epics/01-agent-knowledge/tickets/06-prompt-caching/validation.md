# Validation 06 · Prompt caching

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Ticket: `06-prompt-caching`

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
- `C` means `{"page":{"path":"/","label":"Home","kind":"home"}}`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; a passing test with a title containing `cache` |
| 2 | `curl -s -N -X POST http://localhost:3010/conversations/val-cache/turns $H -d '{"text":"Say hello in one word.","context":'"$C"'}'` | Ends with `event: done` |
| 3 | `curl -s -N -X POST http://localhost:3010/conversations/val-cache/turns $H -d '{"text":"Say goodbye in one word.","context":'"$C"'}'` | Ends with `event: done` |
| 4 | Read the assistant terminal output since step 3 | The first `assistant.model` line after step 3 has `cacheReadInputTokens` greater than 0 |
| 5 | `curl -s -N -X POST http://localhost:3010/conversations/val-cache2/turns $H -d '{"text":"Search your tools for the word versions, then answer in one sentence.","context":'"$C"'}'` | Ends with `event: done`; the stream has a `tool.started` named `search_tools` |
| 6 | Read the assistant terminal output since step 5 | There are at least two `assistant.model` lines for that turn and the second has `cacheReadInputTokens` greater than 0 |
| 7 | Stop the service; start it with `ASSISTANT_PROMPT_CACHE=false` added to the same command; repeat steps 2 and 3 with conversation id `val-cache3` | Every `assistant.model` line since the restart has `cacheReadInputTokens` 0 and `cacheWriteInputTokens` 0 |
| 8 | `grep -c "ASSISTANT_PROMPT_CACHE" services/assistant/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server
docker rm -f assistant-pg-validate
```
