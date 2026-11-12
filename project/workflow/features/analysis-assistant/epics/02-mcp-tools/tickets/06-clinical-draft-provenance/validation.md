# Validation 06 · Clinical draft provenance on add block

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Ticket: `06-clinical-draft-provenance`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Last three in the background. Ready when: `curl -s http://localhost:5162/health` answers 200; `curl -s http://localhost:5160/health` answers 200; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5172, 5162, 5160 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`.
- `I` means `npx -y @modelcontextprotocol/inspector --cli http://localhost:5160/mcp --transport http --header "X-Organization-Id: northgate-health"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/titration check` then `pnpm --filter @titration/titration test` | Both exit 0 |
| 2 | `pnpm --filter @titration/mcp check` then `pnpm --filter @titration/mcp test`; `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test` | All exit 0 |
| 3 | `curl -s -X POST $H -H "Idempotency-Key: cd1" -d '{"type":"commentary","code":"The rate rose in September.","clinicalDraft":{"draftedBy":"Assistant"}}' $A/blocks` | 200 or 201; the last block has `"clinicalDraft"` with `"draftedBy":"Assistant"` and a pending status |
| 4 | `curl -s -X POST $H -H "Idempotency-Key: cd2" -d '{"type":"commentary","code":"Plain note."}' $A/blocks` | The last block has `"clinicalDraft":null` |
| 5 | `$I --method tools/call --tool-name titration_add_block --tool-arg analysisId=pending-by-weekday --tool-arg type=commentary --tool-arg code="Drafted through the MCP."` then `curl -s $H $A` | The last block has `clinicalDraft.draftedBy` `Assistant` |
| 6 | `$I --method tools/call --tool-name titration_add_block --tool-arg analysisId=pending-by-weekday --tool-arg type=query --tool-arg code="select 1 as n"` then `curl -s $H $A` | The last block has `"clinicalDraft":null` |
| 7 | `$I --method tools/list` | No tool name contains `approve` |
| 8 | Open http://localhost:5184/analyses/pending-by-weekday/editor; take a snapshot | A row reads `Clinical draft · needs review`; the head contains `clinical draft` with a count of 2 or more |
| 9 | Click the row of the block whose text is `The rate rose in September.`; take a snapshot | The detail contains `Drafted by the Assistant` |
| 10 | Open http://localhost:5184/; take a snapshot | A row containing `Needs review` names `Pending by Weekday` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-validate titration-hfs-validate
```
