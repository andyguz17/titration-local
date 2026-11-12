# Validation 04 · Agents declared in files

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Ticket: `04-agents-declared-in-files`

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

Last two in the background. Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"` and `"configured":true`; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5488, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests with titles containing `frontmatter`, `delegate` and `confirm_plan` |
| 2 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; a passing test with a title containing `Working:` |
| 3 | `curl -s http://localhost:3010/capabilities $H` | `agents[0]` has `"id":"assistant"` and `"model":"claude-sonnet-5-5"`; another entry has `"id":"page-explainer"` and `"model":"claude-haiku-5-5"`; `tools` has `"name":"delegate_page-explainer"` with `"exposure":"fixed"` |
| 4 | `curl -s -N -X POST http://localhost:3010/conversations/val-agent/turns $H -d '{"text":"Delegate to the page explainer: in two sentences, what is an analysis in Titration?","context":{"page":{"path":"/","label":"Home","kind":"home"}}}' \| tee /tmp/val-agent.txt` | Ends with `event: done` and `"status":"answered"`; the file has `event: tool.started` with `"name":"delegate_page-explainer"`, at least one later `data:` line containing `"agent":"page-explainer"`, and a `tool.finished` with the same name |
| 5 | Read the assistant terminal output since step 4 | One `assistant.model` line has `agent` `page-explainer` and `model` `claude-haiku-5-5`; another has `agent` `assistant` and `model` `claude-sonnet-5-5` |
| 6 | `curl -s http://localhost:3010/conversations/val-agent $H` | The turn's `steps` include one with `"name":"delegate_page-explainer"` and at least one with `"agent":"page-explainer"` |
| 7 | Open http://localhost:5184; press Control+j; click "New conversation"; type `Delegate to the page explainer: in three sentences, what is Titration?`; press Enter; take snapshots every 2 s until `Send` is back (up to 60 s) | At least one snapshot shows a line starting with `Working: Page explainer` |
| 8 | Stop the assistant server; `mv services/assistant/.agent/agents/assistant.md /tmp/assistant.md.bak`; start the server with the same command; wait 10 s; then `mv /tmp/assistant.md.bak services/assistant/.agent/agents/assistant.md` | The process exited and its output names `.agent/agents/assistant.md` |
| 9 | `ls services/assistant/src/conversation/instructions.md` | No such file |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both dev servers
docker rm -f assistant-pg-validate
```
