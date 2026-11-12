# Validation 02 · Selection starters in the catalog

Feature: `assistant-selection-ask` · Epic: `02-selection-context-and-starters` · Ticket: `02-selection-starters-catalog`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`, the server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name assistant-pg-selask -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5492:5432 -d postgres:17
pnpm install --frozen-lockfile
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5492/assistant pnpm --filter @titration/assistant dev
```

Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"`.

## Preconditions

- Docker Desktop with Linux containers; ports 5492 and 3010 free.
- `HE` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `HV` the same with `X-User-Role: viewer`.
- `S` means `| python -I -c "import json,sys;print(json.dumps([s['text'] for s in json.load(sys.stdin)['starters']]))"` (jq is not installed on this machine; the output is the same JSON list).
- `N` means `| python -I -c "import json,sys;print(json.dumps([c['name'] for c in json.load(sys.stdin)['commands']]))"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests whose titles contain `selection` |
| 2 | `ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5492/assistant pnpm --filter @titration/assistant test:e2e --reporter=verbose` | Exit 0; passing tests whose titles contain `selection` |
| 3 | `ls services/assistant/migrations/0013_selection_starters.sql` | The file exists |
| 4 | `curl -s "http://localhost:3010/catalog?page=analysis-document&selection=text" $HE $S` | `["Cite the run","Explain this passage","Rewrite it","Make it shorter"]` |
| 5 | `curl -s "http://localhost:3010/catalog?page=analysis-document&selection=text" $HE  $N` | Contains `cite-run`, `explain-passage`, `rewrite-passage`, `shorten-passage` |
| 6 | `curl -s "http://localhost:3010/catalog?page=analysis-document&selection=text" $HV $S` | `["Cite the run","Explain this passage"]` |
| 7 | `curl -s "http://localhost:3010/catalog?page=analysis-editor&selection=chart-point" $HE $S` | `["Explain this point","Rows behind it","Why it changed","Annotate"]` |
| 8 | `curl -s "http://localhost:3010/catalog?page=analysis-document" $HE > a.json; curl -s "http://localhost:3010/catalog?page=analysis-document&selection=table-row" $HE > b.json; diff a.json b.json; rm a.json b.json` | No difference |
| 9 | `curl -s "http://localhost:3010/catalog?page=analysis-document" $HE  $N` | Contains none of `explain-passage`, `rewrite-passage`, `shorten-passage`, `cite-run`, `explain-point`, `why-changed`, `rows-behind`, `annotate-point` |
| 10 | `curl -s -o /dev/null -w "%{http_code}" "http://localhost:3010/catalog?page=analysis-document&selection=Bad%20Kind" $HE` | `400`; repeating without `-o` shows `"code":"invalid_query"` and a message containing `selection` |
| 11 | `curl -s "http://localhost:3010/catalog?page=home&selection=text" $HE $S` | The same list as `curl -s "http://localhost:3010/catalog?page=home" $HE $S` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the Assistant dev server
docker rm -f assistant-pg-selask
```
