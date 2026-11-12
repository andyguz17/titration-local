# Validation 02 · Titration requests and stores the summary

Feature: `analysis-versions` · Epic: `05-ai-summary-of-changes` · Ticket: `02-titration-requests-the-summary`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the environment of the Assistant's terminal (inherit it; never print it).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:3010/health` answers 200 with `"model":{"configured":true}` and `"database":"available"`; `curl -s http://localhost:5162/health` answers 200; `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5487, 5488, 5172, 5162, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`.
- Save 0.1: `curl -s -X POST $H -H "Idempotency-Key: a1" -d '{"message":"First save","blocks":[]}' $A/versions`. `CODE` is the `code` of block `pending-by-weekday-b1` from `curl -s $H $A`.
- `SAVE2` means `curl -s -X POST $H -H "Idempotency-Key: a2" -d "{\"message\":\"Group by week\",\"blocks\":[{\"id\":\"pending-by-weekday-b1\",\"code\":$(printf '%s' "$CODE"$'\n'"-- grouped by week" \| jq -Rs .)}]}" $A/versions` (change the key and the appended comment for later saves).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `SAVE2` and time it | 201 within 2 seconds; `"number":"0.2"`, `summary.status` `"pending"` |
| 2 | Open http://localhost:5184/analyses/pending-by-weekday/history/0.2 at once | Under "What changed" the line "Writing a summary of the changes…" shows (if the summary was already written, skip to step 3's expectation) |
| 3 | Wait up to 30 seconds watching the page | The waiting line disappears; block 1's row shows a sentence as its main line and "Code changed · +1 −0 lines" in small text below it |
| 4 | `curl -s $H $A/versions/0.2 \| jq '{s: .summary, b: [.changes.blocks[] \| select(.blockId=="pending-by-weekday-b1") \| .summary]}'` | `s.status` `"ready"`, `s.model` starting `claude-haiku`, `s.inputTokens` and `s.outputTokens` > 0, `s.updatedAt` set; `b[0]` a non-empty string of at most 140 characters; every other block's `summary` in the full response is `null` |
| 5 | Reload the page | The same sentence shows at once, no waiting line |
| 6 | Look at the Titration terminal | One line containing `summary ready` (or the structured equivalent with `Outcome` `ready`) for `0.2` with token numbers and no sentence text |
| 7 | Stop the Assistant terminal (Ctrl+C); save 0.3 with the comment `-- second change` and key `a3`; open History 0.3 | The waiting line shows, then within 70 seconds disappears; block 1's row shows only "Code changed · +1 −0 lines"; nothing on the page reads "error"; `curl -s $H $A/versions/0.3 \| jq -r .summary.status` is `skipped` |
| 8 | Start the Assistant again; `curl -s -X POST $H -H "Idempotency-Key: a4" $A/versions/0.1/restore \| jq -r .number`, then after 30 seconds `curl -s $H $A/versions/0.4 \| jq -r .summary.status` | `0.4`, then `ready` |
| 9 | `curl -s -X POST $H -H "Idempotency-Key: a5" $A/versions/0.4/restore \| jq -r .summary.status` | `skipped` (no changes) |
| 10 | Stop Titration; start it again with the same variables plus `Summaries__Enabled=false`; save 0.6 with the comment `-- third change` and key `a6` | The answer has `summary.status` `"skipped"`; History 0.6 shows no waiting line and the fact line only. Then restart Titration without `Summaries__Enabled` |
| 11 | `grep -n "Summaries" services/titration/README.md apphost/README.md` and `grep -n "WithReference(assistant)" apphost/apphost.cs` | At least one match in each file |
| 12 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
