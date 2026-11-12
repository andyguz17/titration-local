# Validation 01 · Turn selection contract

Feature: `assistant-selection-ask` · Epic: `02-selection-context-and-starters` · Ticket: `01-turn-selection-contract`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name assistant-pg-selask -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5492:5432 -d postgres:17
pnpm install --frozen-lockfile
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5492/assistant pnpm --filter @titration/assistant dev
```

Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"` and `"configured":true`.

## Preconditions

- Docker Desktop with Linux containers; ports 5492 and 3010 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.
- `CTX` means `"page":{"path":"/analyses/tests-pending-at-discharge/document","label":"Tests Pending at Discharge · Document","kind":"analysis-document"},"item":{"id":"tests-pending-at-discharge","kind":"analysis","label":"Tests Pending at Discharge"}`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests whose titles contain `selection`, among them one about the summary and one about the log line |
| 2 | `ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5492/assistant pnpm --filter @titration/assistant test:e2e --reporter=verbose` | Exit 0; passing tests whose titles contain `selection` |
| 3 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests whose titles contain `context.selection` or `sends the selection` |
| 4 | `curl -s -o /dev/null -w "%{http_code}" -X POST http://localhost:3010/conversations/val-sel-1/turns $H -d '{"text":"hi","context":{CTX,"selection":{"kind":"text","label":"Selected text"}}}'` (replace `CTX`) | `400`; repeating without `-o` shows `"code":"invalid_body"` and a message containing `selection` |
| 5 | Same as 4 with `"selection":{"kind":"Text Kind","id":"b8","label":"Selected text"}` | `400`, `invalid_body` |
| 6 | `curl -s -N -X POST http://localhost:3010/conversations/val-sel-2/turns $H -d '{"text":"Answer with the single word yes.","context":{CTX,"selection":{"kind":"text","id":"tests-pending-at-discharge-b8","label":"Selected text","excerpt":"Add a Friday review of tests still pending from discharges since Monday."}}}'` (wait for the stream to end, up to 60 s) | The stream ends with a `done` event (or the final turn status) |
| 7 | `curl -s http://localhost:3010/conversations/val-sel-2 $H` | The turn's `context.selection` is exactly `{"kind":"text","id":"tests-pending-at-discharge-b8","label":"Selected text","excerpt":"Add a Friday review of tests still pending from discharges since Monday."}` |
| 8 | `curl -s http://localhost:3010/conversations $H` | The entry `val-sel-2` has `"selection":{"kind":"text","id":"tests-pending-at-discharge-b8","label":"Selected text"}` and no `excerpt` inside it; an entry without a selection (create one with step 6's command on `val-sel-3` without `"selection"`) has `"selection":null` |
| 9 | Read the Assistant terminal output since step 6 | The `assistant.turn` line of `val-sel-2` has `selectionKind` `text`; no line contains `Friday review` or `Selected text` |
| 10 | `grep -n "Selection as context" docs/decisions/0018-assistant-contract.md` | One line |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the Assistant dev server
docker rm -f assistant-pg-selask
```
