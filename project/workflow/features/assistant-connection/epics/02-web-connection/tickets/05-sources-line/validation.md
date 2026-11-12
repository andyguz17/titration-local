# Validation 05 · Sources line

Feature: `assistant-connection` · Epic: `02-web-connection` · Ticket: `05-sources-line`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Third and fourth in the background, `ANTHROPIC_API_KEY` exported. Ready when: `curl -s http://localhost:3010/health` contains `"configured":true` and `http://localhost:5184` answers 200.

## Preconditions

- The database is empty; the browser profile has no storage for localhost:5184.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `sources` and `data as of` |
| 2 | Open http://localhost:5184; press Control+j; click "New conversation"; type `Answer with the single word pong.`; press Enter; wait until `Send` is back (up to 60 s); take a snapshot | The answer contains `pong`; the panel text contains neither `data as of` nor `sample` nor `From run` |
| 3 | `grep -rn "data as of" apps/web/src --include=*.tsx \| grep -v test` | Only lines inside the component that renders a turn's `sources` (no literal sample value such as `2026-10-06` in any non-test file: `grep -rn "2026-10-06" apps/web/src --include=*.tsx \| grep -v test` prints nothing) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both background servers
docker rm -f titration-validate-pg
```
