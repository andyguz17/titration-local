# Validation 02 · MCP document tools

Feature: `analysis-plans` · Epic: `01-documents` · Ticket: `02-mcp-document-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true Documents__Path=C:/Users/andyg/AppData/Local/Temp/titration-documents-validate pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp pnpm --filter @titration/assistant dev
```

If `docker ps` already shows `titration-pg-validate` (5487), `assistant-pg-validate` (5488) and `titration-hfs-validate` (5172), reuse them and skip the `docker run` lines (do not remove them at teardown either). Last three in the background. Ready when: `curl -s http://localhost:5162/health` has `"documents":"ready"`, `curl -s http://localhost:5160/health` answers 200, `curl -s http://localhost:3010/health` has `"mcp":"available"`.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160 and 3010 free.
- `policy.md` in the scratchpad containing `Potassium is retested after 12 hours.`
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `J` means `-H "Content-Type: application/json"`; `C` means `{"page":{"path":"/","label":"Home","kind":"home"}}`; `U` means `http://localhost:3010/conversations/val-doc-tools`.
- Upload and link: `curl -s -X POST http://localhost:5162/documents $H -F "file=@policy.md;type=text/markdown"` (note `id` as `ID`), then `curl -s -X POST http://localhost:5162/documents/$ID/link $H $J -d '{"analysisId":"pending-by-weekday"}'`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/mcp check` then `pnpm --filter @titration/mcp test` | Both exit 0; passing tests whose names contain `Document` |
| 2 | `curl -s http://localhost:3010/capabilities $H` | Contains `titration_list_documents` and `titration_get_document` |
| 3 | `curl -s -N -X POST $U/turns $H $J -d '{"text":"Use titration_list_documents on analysis pending-by-weekday and tell me the names of the documents.","context":'"$C"'}'` | The stream has `tool.started` with `"name":"titration_list_documents"`, ends with `done`, and the answer contains `policy.md` |
| 4 | `curl -s -N -X POST $U/turns $H $J -d '{"text":"Use titration_get_document on document '"$ID"' and tell me its media type.","context":'"$C"'}'` | `tool.started` with `"name":"titration_get_document"`; the answer contains `text/markdown` |
| 5 | `curl -s -N -X POST $U/turns $H $J -d '{"text":"Use titration_get_document on document does-not-exist and tell me what happened.","context":'"$C"'}'` | The answer contains `not found` (any case) |
| 6 | `grep -n "titration_list_documents\|titration_get_document\|titration_list_runs\|titration_get_view_profile" services/mcp/README.md` | Four lines |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
rm -rf C:/Users/andyg/AppData/Local/Temp/titration-documents-validate
```
