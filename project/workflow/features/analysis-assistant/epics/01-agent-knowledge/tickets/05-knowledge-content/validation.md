# Validation 05 · Knowledge content

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Ticket: `05-knowledge-content`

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
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; a passing test with a title containing `150` or `frontmatter` |
| 2 | `curl -s http://localhost:3010/capabilities $H` | `skills` has entries with ids `titration-overview`, `tool-choice`, `page-home`, `page-analyses`, `page-analysis-editor`, `page-analysis-data`, `page-analysis-document`, `page-analysis-runs`, `page-analysis-history`, `page-analysis-publish`; the agent `page-explainer` lists nine skills |
| 3 | `grep -L "## Controls" services/assistant/.agent/skills/page-*/SKILL.md` | Prints nothing |
| 4 | `wc -l services/assistant/.agent/skills/*/SKILL.md services/assistant/.agent/agents/*.md` | No file over 150 lines |
| 5 | `grep -c -i "chat" services/assistant/.agent/agents/assistant.md` | 0 |
| 6 | `grep -c "confirm_plan\|delegate_page-explainer\|delegate_block-author\|tool-choice" services/assistant/.agent/agents/assistant.md` | 4 or more |
| 7 | `curl -s -N -X POST http://localhost:3010/conversations/val-know/turns $H -d '{"text":"What does the Run button do, and what does Save version do? Two sentences.","context":{"page":{"path":"/analyses/pending-by-weekday/editor","label":"Pending by Weekday · Editor","kind":"analysis-editor"},"item":{"id":"pending-by-weekday","kind":"analysis","label":"Pending by Weekday"}}}'` | Ends with `event: done` and `"status":"answered"`; the answer text mentions `Run` and `version` |
| 8 | Read the assistant terminal output since step 7 | An `assistant.model` line of that turn has `pageGuide` `page-analysis-editor` |
| 9 | `curl -s -N -X POST http://localhost:3010/conversations/val-know2/turns $H -d '{"text":"What is a clinical draft? Two sentences.","context":{"page":{"path":"/","label":"Home","kind":"home"}}}' \| tee /tmp/val-know2.txt` | Ends with `event: done`; the answer text contains `review` (any case); the file has an `event: skill` with `"name":"titration-overview"` or a `tool.started` with `"name":"delegate_page-explainer"` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server
docker rm -f assistant-pg-validate
```
