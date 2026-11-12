# Epic 03 · Describe it

Feature: `analysis-plans` · Status: see `state.json`

## Goal

The third way to start an analysis exists end to end: on New analysis the person picks Describe it to the Assistant, writes the question, attaches documents and presses Draft the analysis; the Conversation opens on that page and the Assistant proposes a name and a Plan; Approve plan creates the analysis with that name, links the documents, and the page opens the Editor where the Plan goes on adding blocks. Rejecting leaves nothing behind. Home shows a Start here panel when the Organization has no analyses, with the way in.

## Why this is one testable unit

Everything is seen in the browser and confirmed with `GET /analyses` and `GET /analyses/{id}/documents`.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true Documents__Path=C:/Users/andyg/AppData/Local/Temp/titration-documents-validate pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp ASSISTANT_TITRATION_URL=http://localhost:5162 pnpm --filter @titration/assistant dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184/analyses/new. Ready when: the page shows "New analysis", `curl -s http://localhost:5162/health` has `"hfs":"ready"` and `"documents":"ready"`, `curl -s http://localhost:3010/health` has `"mcp":"available"`.

## Scenarios

### S1 · Describe it

- Given: New analysis
- When: the person picks "Describe it to the Assistant", writes "Which send-out tests come back after the patient is discharged, and from which reference labs?", attaches `policy.md` and presses Draft the analysis
- Then: the dock opens with a Conversation whose first message is the question with "policy.md" under it; the detail says "The Assistant is drafting the plan in the Conversation."; within three minutes the Conversation shows a Plan with a name line and steps waiting for Approve plan; `GET /analyses` has no new analysis

### S2 · Approve creates it and the Editor follows

- Given: the Plan of S1 waiting
- When: the person presses Approve plan
- Then: the Conversation shows "Created <name> · Open" and the page opens `/analyses/<id>/editor` with that name in the head; the Plan goes on in the same Conversation, adding one block per step; `GET /analyses/<id>/documents` lists `policy.md`

### S3 · Reject leaves nothing

- Given: a new Plan waiting on New analysis
- When: the person presses Reject
- Then: the Conversation says nothing was created; `GET /analyses` count is unchanged; the detail offers Start over

### S4 · Start here

- Given: titration started without sample analyses (no `ProductDatabase__SeedSamples`)
- When: the person opens Home
- Then: one Start here panel reads "Nothing here yet. Create your first analysis or describe it to the Assistant." with New analysis and Describe it to the Assistant; the margin says "Nothing yet"; Describe it to the Assistant lands on New analysis with Describe it selected

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-describe-it-page` | M | 01-documents/04, 02-plan-in-the-service/02 | The option, the detail, the question, the attach row, Draft the analysis, the Conversation on the page, `?start=describe` |
| `02-approval-creates-the-analysis` | M | 02-plan-in-the-service/02, 01-documents/01 | `POST /analyses`, `titration_create_analysis`, the orchestrator's Describe it rules, the hand-over to the Editor |
| `03-home-start-here` | S | none | The Start here panel on Home |
