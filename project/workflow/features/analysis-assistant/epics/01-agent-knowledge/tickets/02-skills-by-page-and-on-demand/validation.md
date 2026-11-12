# Validation 02 · Skills by page and on demand

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Ticket: `02-skills-by-page-and-on-demand`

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

- Port 5488 and 3010 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests with titles containing `This page`, `autoload` and `skill` |
| 2 | `curl -s http://localhost:3010/capabilities $H` | `skills` contains an entry with `"id":"page-home"` and `"autoload":"page"` and one with `"id":"titration-overview"` and `"autoload":null` |
| 3 | `curl -s -N -X POST http://localhost:3010/conversations/val-skill/turns $H -d '{"text":"Load the skill titration-overview and tell me in one sentence what a run is.","context":{"page":{"path":"/","label":"Home","kind":"home"}}}' \| tee /tmp/val-skill.txt` | Ends with `event: done`; the file contains a line `event: skill` whose `data:` contains `"name":"titration-overview"` |
| 4 | `curl -s http://localhost:3010/conversations/val-skill $H` | The turn's `steps` contain `{"kind":"skill","name":"titration-overview"...}` |
| 5 | `curl -s -N -X POST http://localhost:3010/conversations/val-skill2/turns $H -d '{"text":"In one sentence, what does this page show?","context":{"page":{"path":"/","label":"Home","kind":"home"}}}'` | Ends with `event: done` with `"status":"answered"`; the answer text mentions `analyses` or `runs` |
| 6 | Read the assistant terminal output since step 5 | The `assistant.model` line of that turn has `pageGuide` `page-home` |
| 7 | Stop the service; start it again with `ASSISTANT_SKILLS_DIR=/nowhere` added to the same command | The process exits within 10 s and the output contains `/nowhere` |
| 8 | `ls services/assistant/.agent/skills` | Contains `page-home` and `titration-overview`, each with a `SKILL.md` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server
docker rm -f assistant-pg-validate
```
