# Validation 01 · Conversations from the service

Feature: `assistant-connection` · Epic: `03-history-from-the-service` · Ticket: `01-conversations-from-the-service`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Third and fourth in the background, `ANTHROPIC_API_KEY` exported. Ready when: `curl -s http://localhost:3010/health` contains `"database":"available"` and `"configured":true`, and `http://localhost:5184` answers 200.

Headers `H`: `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Preconditions

- The database is empty; the browser profile has no storage for localhost:5184.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `On this page`, `Elsewhere`, `turns` and `kept by the Assistant` |
| 2 | `curl -s -N -X POST http://localhost:3010/conversations/hist-1/turns $H -d '{"text":"Answer with the word one.","context":{"page":{"path":"/","label":"Home"}}}' > /dev/null; curl -s -N -X POST http://localhost:3010/conversations/hist-2/turns $H -d '{"text":"Answer with the word two.","context":{"page":{"path":"/sources","label":"Sources"}}}' > /dev/null` | Both commands finish within 60 s each |
| 3 | Open http://localhost:5184 in the browser; press Control+j; take a snapshot | The All conversations list shows a section `On this page` containing `Answer with the word one.` with meta containing `Home · 1 turn`, and a section `Elsewhere` containing `Answer with the word two.` with meta containing `Sources · 1 turn`; the footnote reads `Conversations are kept by the Assistant for each Organization.` |
| 4 | Click `Answer with the word one.`; wait until the answer text is visible (up to 10 s); take a snapshot | The question and an answer containing `one` are shown |
| 5 | In the browser run `localStorage.clear()`; reload; press Control+j if the panel is closed; click the All conversations control if a conversation is open; take a snapshot | Both conversations are still listed |
| 6 | `grep -rniE "\bchats?\b" apps/web/src --include=*.tsx \| grep -v test` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both background servers
docker rm -f titration-validate-pg
```
