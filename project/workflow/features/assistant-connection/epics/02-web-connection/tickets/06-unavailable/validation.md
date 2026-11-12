# Validation 06 · Unavailable

Feature: `assistant-connection` · Epic: `02-web-connection` · Ticket: `06-unavailable`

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
| 1 | `pnpm --filter @helios/ui check` then `pnpm --filter @helios/ui test` | Both exit 0 |
| 2 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `Reconnecting`, `not connected`, `Not sent` and `probe` |
| 3 | Open http://localhost:5184; press Control+j; take a snapshot | No text `Reconnecting to the Assistant…` on the page |
| 4 | Stop the assistant server process (the one on port 3010); keep the web server running. In the browser click "New conversation"; type `Hello`; press Enter; wait 3 s; take a snapshot | Under the question a red line reads `Not sent · the Assistant is not connected` with a `Retry` control; the panel shows the title `The Assistant is not connected` and the line `Your question is kept in this conversation and can be sent again when the Assistant is back.` followed by `Ctrl+K still searches.` or `⌘K still searches.`; a bar directly under the topbar reads `Reconnecting to the Assistant…` |
| 5 | Press Control+k; take a snapshot; press Escape | The command palette opened |
| 6 | Start the assistant server again with the same command as in Setup; wait until `curl -s http://localhost:3010/health` answers 200; then wait 20 s; take a snapshot without reloading | The `Reconnecting to the Assistant…` bar is gone and the `The Assistant is not connected` title is gone |
| 7 | Click `Retry` on the `Not sent` line; wait until `Send` is back (up to 60 s); take a snapshot | A new turn `Hello` below the first one has answer text; the first turn still shows `Not sent` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both background servers
docker rm -f titration-validate-pg
```
