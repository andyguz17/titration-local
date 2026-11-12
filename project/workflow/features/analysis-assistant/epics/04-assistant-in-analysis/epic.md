# Epic 04 · Assistant in analysis

Feature: `analysis-assistant` · Status: see `state.json`

## Goal

The happy path from Home to Runs happens in the Conversation. Ask in the head and Ask to add open the Conversation on the analysis. The Assistant creates an analysis, offers block 2, writes SQL, compute, chart and commentary blocks through the block-author subagent (the code lands in the Editor as unsaved changes, like a hand edit), runs a block or the analysis and reads the result, fixes a block that failed, and after one confirmed plan saves a version, restores one, publishes or deprecates. Every action is a line in the Conversation and the page re-reads itself. All conversations shows the ones on this analysis. Every tool call is logged with its ids and no PHI.

## Why this is one testable unit

Everything is visible in the Editor, in Runs, in History and in the Conversation, and the outcome of every action can be confirmed with `GET /analyses/...`. Someone without code knowledge walks the happy path and sees each step land in the page.

## Start

Same servers as epic 02 plus the web (`titration-pg-validate`, `assistant-pg-validate`, `titration-hfs-validate` with the FHIR sample loaded, the `titration-analysis-runtime:1` image, titration on 5162, mcp on 5160, assistant on 3010 with `ASSISTANT_MCP_URL=http://localhost:5160/mcp`, web on 5184 with `services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true`). Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`; `ANTHROPIC_API_KEY` inherited by the Assistant's terminal.

Open: http://localhost:5184. Ready when: the Shell shows, `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`, `curl -s http://localhost:3010/health` answers 200 with `"mcp":"available"`.

`H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `T` means `http://localhost:5162/analyses`.

## Scenarios

### S1 · Ask opens the Conversation on the analysis

- Given: `/analyses/pending-by-weekday/editor`
- When: the person presses Ask in the head
- Then: the dock opens with a new Conversation whose chip reads "On Pending by weekday · Editor" and starters for the page; All conversations shows the group "On this analysis" with it

### S2 · Create and get block 2 offered

- Given: Home, a new Conversation
- When: the person sends "Create an analysis called Weekly pending rate in Discharge from the TPAD template and open it", accepts the plan
- Then: the lines "Created Weekly pending rate in Discharge" and "Opened Weekly pending rate · Editor" appear, the Editor shows the new analysis with block 1 marked Not in document, and the Assistant's answer offers block 2 with at least two concrete options (by service line, by week)

### S3 · Write a block as unsaved changes

- Given: S2, the Editor on the new analysis
- When: the person sends "Add block 2: a SQL block with the pending rate by week" and accepts
- Then: the working line shows "Working: Block author · consulting Titration…" or the HFS query at some point; a new block row appears with "Unsaved changes" and the head says "Unsaved changes"; the Conversation lines read "Added block 2 · <title>" and "Wrote block 2 · unsaved"; `curl -s $H $T/<id>` shows the new block (added through the API, like the page's Add block) and the Editor shows the written code as unsaved, exactly as a hand edit

### S4 · Run and read

- Given: S3
- When: the person sends "Run block 2 and tell me what it shows", accepts
- Then: the row goes Running then shows a result; the line "Ran block 2 · ok" appears; the answer names a number from the result and ends with the sources line (run id, de-identified data, data as of)

### S5 · Fix a failed block

- Given: a block whose code has an error (`select * from no_such_view`), run from the page so the row is red
- When: the person sends "Block 3 failed, fix it", accepts
- Then: the Assistant explains the error in plain words, writes new code (row "Unsaved changes") and runs it; the row is no longer red

### S6 · Save, publish, restore, deprecate

- Given: the new analysis with unsaved changes
- When: the person sends "Save a version with the message Weekly rate", accepts; then "Publish it", accepts; then "Restore version 0.1", accepts; then "Deprecate it", accepts
- Then: after each one the page refreshes by itself: the head shows the version number then the Published badge then a new version in History then the Deprecated banner; each has its line in the Conversation; `GET $T/<id>/versions` lists them in that order

### S7 · Logged, no PHI

- Given: S4 done
- When: the person reads the assistant and mcp terminals
- Then: each tool call has one log line with `organization`, `user`, `conversation`, `turn`, `tool`, `durationMs` and `ok`; no log line contains SQL result rows or patient names

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ask-entry-points-and-on-this-analysis` | M | epic 01 ticket 01 | Ask in the head and Ask to add open the Conversation on the analysis; starters; "On this analysis" group |
| `02-analysis-client-tools` | L | epic 03 ticket 04 | `read_analysis`, `select_block`, `set_block_code`, `open_segment`, `run_block`, `run_analysis` registered by the analysis pages |
| `03-block-authoring-skills-and-agent` | M | epic 01 ticket 05, epic 02 ticket 05, 02 | `analysis-sql`, `analysis-compute`, `analysis-chart`, `analysis-commentary` skills; the `block-author` agent |
| `04-create-from-the-conversation-and-block-2` | M | 03 | Create from Home or the library, open it, offer block 2 |
| `05-fix-a-failed-block` | S | 03 | Explain the error, rewrite, run again |
| `06-confirmed-actions-versions-and-publish` | M | 02, epic 02 ticket 05 | Save version, restore, publish, deprecate after one plan; the page refreshes |
| `07-tool-call-logs` | S | epic 02 ticket 05, epic 03 ticket 03 | One structured log line per tool call in the assistant and the MCP, no PHI |
