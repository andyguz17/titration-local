# Epic 05 · AI summary of changes

Feature: `analysis-versions` · Status: see `state.json`

## Goal

The Assistant keeps a table of prompts and runs one without a conversation: `POST /prompts/{id}/run` takes an input and answers the model's text with the tokens used. After each saved version Titration asks it, in the background, for one sentence per changed block, and stores the sentences and the tokens with the version. History shows "Writing a summary of the changes…" until they arrive, then the sentence per block over the fact line; when the switch is off or the Assistant does not answer, the facts stay as the only text and nothing says error.

## Why this is one testable unit

The endpoint is verified with curl against the Assistant; the end-to-end result is verified in History after a Save version, with the Assistant on, off and absent.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must be set in the environment of the Assistant's terminal.

```sh
docker run --name titration-pg-versions -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-versions -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-versions -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184/analyses/pending-by-weekday/history. Ready when: `curl -s http://localhost:3010/health` answers 200 with `"model":{"configured":true}` and `"database":"available"`, and `curl -s http://localhost:5162/health` answers 200.

## Scenarios

### S1 · Run a prompt

- Given: the Assistant up with its database
- When: `curl -s -X POST http://localhost:3010/prompts/version-change-summary/run -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "Content-Type: application/json" -d '{"input":{"analysis":"Pending by Weekday","blocks":[{"blockId":"b1","type":"query","title":"Pending tests","change":"changed","facts":["Code changed · +1 −0 lines"],"diff":[{"kind":"added","text":"-- grouped by week"}]}]}}'`
- Then: 200 with `output` holding JSON whose `blocks[0].blockId` is `"b1"` and whose `summary` is one sentence, `model` starting `claude-haiku`, and `usage.inputTokens` and `usage.outputTokens` greater than 0; `POST /prompts/nope/run` answers 404 `prompt_not_found`

### S2 · The sentence arrives in History

- Given: the analysis open in the Editor with one edit in block 1
- When: the person saves version "Group by week" and opens History
- Then: the detail shows "Writing a summary of the changes…" under "What changed"; within 30 seconds the line disappears and block 1's row shows a sentence as its main line with "Code changed · +1 −0 lines" in small text under it; reloading the page shows the same sentence at once

### S3 · Assistant absent

- Given: the Assistant stopped (Ctrl+C in its terminal)
- When: the person saves another version and opens it in History
- Then: the waiting line shows and then disappears within 60 seconds; the row shows only "Code changed · +1 −0 lines"; nothing on the page says error; `GET /analyses/pending-by-weekday/versions/<number>` has `"summary":{"status":"skipped"}`

### S4 · Switch off

- Given: Titration restarted with `Summaries__Enabled=false`
- When: the person saves a version and opens it in History
- Then: no waiting line appears; the facts are the only text; the version's `summary.status` is `"skipped"`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-prompts-store-and-run-endpoint` | M | none | The `prompts` table with the `version-change-summary` default and `POST /prompts/{id}/run` in the Assistant |
| `02-titration-requests-the-summary` | M | 01, epic 01 ticket 03, epic 02 ticket 02 | Titration's background request after each version, the switch, the stored result and tokens, the Aspire reference |
