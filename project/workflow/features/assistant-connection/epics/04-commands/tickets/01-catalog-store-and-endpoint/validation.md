# Validation 01 · Catalog store and endpoint

Feature: `assistant-connection` · Epic: `04-commands` · Ticket: `01-catalog-store-and-endpoint`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_SAMPLE_COMMANDS=true ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3011 pnpm --filter @titration/assistant start
```

Third and fourth in the background from the worktree root, no `ANTHROPIC_API_KEY` needed. Ready when: `curl -s http://localhost:3010/health` and `curl -s http://localhost:3011/health` both contain `"database":"available"` (retry every 5 s, up to 60 s).

## Preconditions

- The database is empty.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test` | Both exit 0 |
| 2 | `ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant pnpm --filter @titration/assistant test:e2e --reporter=verbose` | Exit 0; passing tests whose titles contain `catalog` |
| 3 | `curl -s "http://localhost:3010/catalog?page=home" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"` | JSON `commands` with exactly 3 entries in order `explain` (`"policy":"answers"`), `propose-sample` (`"policy":"proposes"`), `do-sample` (`"policy":"does"`), each with `label` and `description`; `starters` with 2 entries, the first `{"command":"explain","text":"Explain what this page shows"}` |
| 4 | Same as step 3 with `-H "X-User-Role: viewer"` | `commands` has exactly 1 entry, `explain`; `starters` has 1 entry |
| 5 | `curl -s "http://localhost:3011/catalog?page=home" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"` | `commands` has exactly 1 entry, `explain` |
| 6 | `curl -s -w "\n%{http_code}" "http://localhost:3010/catalog?page=nowhere" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"` | `400`; body contains `"code":"invalid_query"` |
| 7 | `curl -s -o /dev/null -w "%{http_code}" "http://localhost:3010/catalog?page=home" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"` | `400` |
| 8 | `docker exec titration-validate-pg psql -U postgres -d assistant -c "select organization_id, name, sample from commands order by name"` | 3 rows, all with `organization_id` `*`; `do-sample` and `propose-sample` with `sample` `t`, `explain` with `f` |
| 9 | `grep -c "ASSISTANT_SAMPLE_COMMANDS" services/assistant/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both background services
docker rm -f titration-validate-pg
```
