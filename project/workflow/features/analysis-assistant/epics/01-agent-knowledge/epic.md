# Epic 01 · Agent knowledge

Feature: `analysis-assistant` · Status: see `state.json`

## Goal

The Assistant knows where the person is and what Titration is. Every turn carries the page (kind, label) and the analysis on it; the composer chip reads "On Pending by weekday · Editor". The guide of the current page loads by itself and task skills load when the model asks for them. Subagents are Markdown files with frontmatter (model, skills, tools) that the orchestrator calls as `delegate_<name>` tools, and their progress shows in the Conversation. The model does not carry every tool definition: each agent has a fixed set and finds the rest with `search_tools`; the system prompt and tools are cached between model calls. The scripted sample commands are gone. `/capabilities` shows all of it.

## Why this is one testable unit

Everything is observable through `GET /capabilities`, the SSE stream of a turn (`skill`, `tool.started`, `tool.finished` events and their names), `GET /conversations/:id`, the model-call logs and the composer chip in the browser. No MCP tool and no client tool is needed: the fixed tools of this epic are the Assistant's own.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184. Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"`, `curl -s http://localhost:5162/health` answers 200, and the Shell shows.

`H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Scenarios

### S1 · The chip names the analysis

- Given: http://localhost:5184/analyses/pending-by-weekday/editor open, Control+j, New conversation
- When: the person looks at the composer
- Then: the context chip reads "On Pending by weekday · Editor"; on `/analyses` it reads "On Analyses"; on `/` it reads "On Home"

### S2 · The Assistant knows the page

- Given: S1 on the Editor
- When: the person sends "What can I do on this page?"
- Then: the working line shows "Loading page guide…" or a `skill` step named `page-analysis-editor` in the turn; the answer names at least Run, Save version and the Data segment; `GET /conversations/:id` shows the turn's `context.page.kind` as `analysis-editor` and `context.item.id` as `pending-by-weekday`

### S3 · Capabilities list what is loaded

- Given: the service running
- When: `curl -s http://localhost:3010/capabilities $H`
- Then: `skills` lists `titration-overview`, `tool-choice`, `page-home`, `page-analyses`, `page-analysis-editor`, `page-analysis-data`, `page-analysis-document`, `page-analysis-runs`, `page-analysis-history`, `page-analysis-publish`; `agents` lists `assistant` (model `claude-sonnet-5-5`), `page-explainer` (model `claude-haiku-5-5`); `tools` lists `search_tools`, `confirm_plan` and `delegate_page-explainer`

### S4 · Delegation shows its progress

- Given: a new conversation on Home
- When: the person sends "Delegate to the page explainer: in two sentences, what is an analysis in Titration?"
- Then: the stream has `tool.started` with name `delegate_page-explainer`, then at least one event carrying `"agent":"page-explainer"`, then `tool.finished`; the answer arrives; the turn in `GET /conversations/:id` has a step named `delegate_page-explainer`

### S5 · Tools are found, not carried

- Given: a new conversation on Home
- When: the person sends "Which tools do you have about versions? Search before answering."
- Then: the stream has `tool.started` named `search_tools`; the service log of that turn's first model call lists fewer than 12 tool names and does not include every `titration_` tool (before epic 02 lands, the search answers with no matches and the Assistant says so)

### S6 · The samples are gone

- Given: a new conversation, role editor
- When: the person types `/` in the composer
- Then: the menu lists `/explain` and no `/propose-sample` or `/do-sample`; `grep -rn "SAMPLE_COMMANDS" apphost services/assistant apps/web` returns nothing

### S7 · Caching

- Given: a conversation with one answered turn
- When: the person sends a second message
- Then: the `assistant.model` log line of the second call has `cacheReadInputTokens` greater than 0

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-page-context-every-turn` | M | none | Page kind, label and item on every turn; the prompt names them; the chip reads "On <name> · <segment>" |
| `02-skills-by-page-and-on-demand` | M | 01 | The `page-<kind>` skill of the current page loads by itself; the others on demand; stable ids; capabilities |
| `03-deferred-tools-and-search` | M | none | Tool registry with fixed and deferred sets, `search_tools`, definitions added to the turn when found |
| `04-agents-declared-in-files` | L | 02, 03 | `agents/<name>.md` with frontmatter; `delegate_<name>` tools; model per agent; progress events |
| `05-knowledge-content` | M | 04 | `assistant.md` orchestrator, `page-explainer.md`, `titration-overview`, `tool-choice`, seven page guides |
| `06-prompt-caching` | S | 03 | System prompt and tools cached; the log shows cache reads |
| `07-retire-sample-commands` | S | none | The scripted sample commands, their flag and their catalog rows removed |
