# Epic 01 · Documents

Feature: `analysis-plans` · Status: see `state.json`

## Goal

Documents exist as a thing of the product: a person or a page uploads a PDF, an image or a text file, `services/titration` keeps it (bytes in an object store behind an adapter, metadata in PostgreSQL, scoped by Organization) and links it to an analysis; the MCP lists and describes them; the Assistant reads one through a `document-reader` subagent that receives the file natively and answers a question about it; and `@helios/ui` has the attach row the New analysis page will use.

## Why this is one testable unit

Every part is observable from outside: the endpoints with `curl`, the MCP tools through the Assistant's capabilities and a Conversation that answers a question only the document can answer, and the attach row in Storybook.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true Documents__Path=C:/Users/andyg/AppData/Local/Temp/titration-documents-validate pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp ASSISTANT_TITRATION_URL=http://localhost:5162 pnpm --filter @titration/assistant dev
pnpm --filter @helios/ui dev
```

Open: http://localhost:6006 (Storybook) and the terminals. Ready when: `curl -s http://localhost:5162/health` answers 200 with `"documents":"ready"`, `curl -s http://localhost:5160/health` answers 200, `curl -s http://localhost:3010/health` answers 200 with `"mcp":"available"`.

`H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `D` means `http://localhost:5162/documents`.

## Scenarios

### S1 · Upload, read back, download

- Given: a text file `policy.md` with the line "Potassium is retested after 12 hours."
- When: `curl -s -X POST $D $H -F "file=@policy.md;type=text/markdown"`
- Then: 201 with `id`, `name` "policy.md", `mediaType` "text/markdown", `sizeBytes`; `GET $D/<id>` answers the same; `GET $D/<id>/content` answers the text with `Content-Type: text/markdown`; an `.exe` upload answers 415

### S2 · Linked to an analysis

- Given: the document of S1 and the sample analysis `pending-by-weekday`
- When: `curl -s -X POST $D/<id>/link $H -H "Content-Type: application/json" -d '{"analysisId":"pending-by-weekday"}'`
- Then: 200 with `analysisId` "pending-by-weekday"; `GET http://localhost:5162/analyses/pending-by-weekday/documents` lists it; another Organization gets 404 on `GET $D/<id>`

### S3 · The Assistant reads it

- Given: the document of S1 and a Conversation on Home with `documents: ["<id>"]` in the turn
- When: the text is "Using delegate_document_reader on the attached document, what is the retest interval for potassium?"
- Then: the stream has `tool.started` for `delegate_document_reader`, the answer contains "12", the assistant terminal logs the document id and never the file content

### S4 · The attach row

- Given: Storybook
- When: the person opens Attach › Default and picks a file
- Then: the row "Attach a document (a policy, a protocol, a paper)" shows the file as a line with its name, size and Remove; a disallowed type shows the line "Only PDF, images, text, Markdown and CSV" and is not listed

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-titration-documents-store` | L | none | Documents table, storage adapter, endpoints, health, Aspire folder |
| `02-mcp-document-tools` | S | 01 | `titration_list_documents`, `titration_get_document` |
| `03-assistant-document-reader` | M | 01 | `document-reader` agent, `delegate_document_reader`, documents on a turn |
| `04-attach-row-and-web-upload` | M | 01 | `Attach` in `@helios/ui`; web service layer for documents |
