# Validation 02 · Delete in the library row menu, confirmed in a box under the row

Feature: `analysis-delete` · Epic: `03-by-hand` · Ticket: `02-library-delete`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, mcp http://localhost:5360, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-delete` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Preconditions

- Two drafts exist: `for n in "Delete test web one" "Delete test web two"; do curl -s -o /dev/null -X POST http://localhost:5362/analyses -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d "{\"name\":\"$n\",\"periodStart\":\"2026-07-01\",\"periodEnd\":\"2026-09-30\"}"; done`
- The sample "Tests Pending at Discharge" is listed in the library as Published.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/analyses` and type `Delete test web` in the library's search box | Two rows: "Delete test web one" and "Delete test web two", both Draft |
| 2 | Open the ⋯ menu of "Delete test web one" | The menu lists "Move to…" and "Delete"; Delete is enabled |
| 3 | Choose Delete | A box appears directly under that row, titled `Delete “Delete test web one”?`; its text ends with "This cannot be undone."; it has the buttons Cancel and Delete; the row "Delete test web one" shows no ⋯ button; "Delete test web two" still shows its ⋯ |
| 4 | Press Cancel | The box is gone; both rows are listed; "Delete test web one" shows its ⋯ again |
| 5 | Open the ⋯ menu of "Delete test web one", choose Delete, press Delete in the box | The box closes and only "Delete test web two" is listed |
| 6 | Reload the page and type `Delete test web` in the search box | Only "Delete test web two" is listed |
| 7 | Replace the search text with `Tests Pending at Discharge` and open the ⋯ menu of the row "Tests Pending at Discharge" (Published) | The menu shows "Delete" disabled, with the text "Deprecate it first." under it |
| 8 | Click the disabled Delete | No box opens; the row is still listed |
| 9 | Check the browser console messages | No error-level message since step 1 |
| 10 | Offline: `pnpm --filter @titration/web test 2>&1 \| grep -E 'Tests +\|failed' \| tail -3` | A `Tests` line with `passed` and no `failed` |
| 11 | Offline: `pnpm --filter @titration/web check 2>&1 \| grep -ci 'error'` | `0` |
| 12 | Offline: `grep -rn '<AlertDialog\|role="dialog"' apps/web/src/pages/analyses/ \| grep -ci 'deleteanalysis\|delete-analysis\|DeleteAnalysis'` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
for f in $(curl -s http://localhost:5362/analyses/folders -H 'X-Organization-Id: northgate-health' | python3 -c "import json,sys; d=json.load(sys.stdin); print(' '.join(x['id'] for x in (d['items'] if isinstance(d,dict) else d)))"); do for i in $(curl -s "http://localhost:5362/analyses?folder=$f" -H 'X-Organization-Id: northgate-health' | python3 -c "import json,sys; print(' '.join(x['id'] for x in json.load(sys.stdin)['items'] if x['title'].startswith('Delete test')))"); do curl -s -o /dev/null -X DELETE http://localhost:5362/analyses/$i -H 'X-Organization-Id: northgate-health'; done; done
```
