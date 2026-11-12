# Epic 02 · Plan in the service

Feature: `analysis-plans` · Status: see `state.json`

## Goal

`services/assistant` runs a Plan the way the person sees it in the design: `confirm_plan` carries a name and up to eight steps, approval is the only gate, every step reports running and done with the block it touched, the Assistant can ask the person a question with options and wait for the answer, Stop (from the person, from a lost connection, or from a failed step) leaves the Plan "stopped after step N" with what it did, and Continue resumes from the next step without a new approval. `services/titration` lets the name of an analysis be updated through the same path as its parameters.

## Why this is one testable unit

Everything is observable with `curl` against the Assistant's stream and `GET /conversations/:id`, and against titration for the name. No page is needed.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp pnpm --filter @titration/assistant dev
```

Open: the terminals. Ready when: `curl -s http://localhost:5162/health` answers 200, `curl -s http://localhost:5160/health` answers 200, `curl -s http://localhost:3010/health` answers 200 with `"mcp":"available"`.

`H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `C` means `{"page":{"path":"/","label":"Home","kind":"home"}}`; `U` means `http://localhost:3010/conversations/<id>`.

## Scenarios

### S1 · A plan with a name and steps, approved and followed

- Given: a Conversation on Home
- When: the text asks for a plan named "Demo" with three steps of kind other ("say A", "say B", "say C") through `confirm_plan`, and the person accepts
- Then: the stream pauses with `confirm` carrying `name` "Demo" and three `steps`; after accept it carries `plan.step` running and done for each index 1 to 3 and ends `answered`; `GET` shows the turn's `plan` with three steps `done`

### S2 · A question in the middle

- Given: a plan whose step 2 asks "Tea or coffee?" with options Tea and Coffee
- When: the Assistant reaches step 2
- Then: the stream has `question` with the two options and `paused` with reason `question`; `GET` shows step 2 `asking`; resuming with answer "Tea" continues the plan and the answer mentions Tea

### S3 · Stop and Continue

- Given: the plan of S2 waiting on its question
- When: `POST .../stop`
- Then: `GET` shows the turn `stopped`, step 1 `done`, step 2 `pending`, `plan.reason` "stopped"; `POST .../continue` opens a new stream that asks the question again, and after the answer `GET` shows the new turn with all three steps `done`

### S4 · The name travels with the parameters

- Given: the sample analysis `pending-by-weekday`
- When: `PUT /analyses/pending-by-weekday` with `{"name":"Pending by weekday v2"}`
- Then: 200 and `GET /analyses/pending-by-weekday` has that name; the MCP tool `titration_update_analysis` does the same from the Conversation

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-update-analysis-name` | M | none | `PUT /analyses/{id}` carries the name with the parameters; MCP tool and web consumers updated |
| `02-plan-with-steps-and-progress` | L | 01 | `confirm_plan` with name and steps, `plan_step`, `plan.step` events, plan state on the turn, orchestrator rules |
| `03-ask-person-tool` | M | 02 | `ask_person` pauses the turn with a question and options; typed text answers |
| `04-stop-failure-and-continue` | M | 02 | Stopped plans keep their progress; `continue` endpoint; orphans closed at start; ADR 0018 amended |
