# Epic 03 · The Assistant makes reports

Feature: `report-artifact` · Status: see `state.json`

## Goal

Asked in a conversation, the Assistant turns an analysis saved to the Library into a report, changes it when asked and says in one or two sentences what it did. It does this through seven report tools of the MCP server and a product skill that tells it what a report is, how its text is written and that every number from the analysis is a reference, never typed. The earlier report skills no longer name tools that do not exist. A report asked for from an analysis that is not in the Library is refused, and the Assistant says the analysis must be saved first.

## Why this is one testable unit

The entry point is the conversation (or the MCP endpoint for the tools alone). The outputs are visible from outside: the tool list of the Assistant, the report that the titration API lists for the conversation (its sections, its references, its version), and the Assistant's one-or-two sentence answer. No web page is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-artifact up
```

Open: http://localhost:5974. Ready when: the web answers 200 and `http://localhost:3800/health` answers 200. The Assistant needs the Anthropic key of the worktree stack (the orchestrator starts it). Ticket 01 can also be walked at the MCP endpoint http://localhost:5960 and with `dotnet test` of `services/mcp/Titration.Mcp.Tests`; ticket 02 has offline checks (`pnpm --filter @titration/assistant test`, grep).

## Scenarios

### S1 · Ask for a report

- Given: an analysis saved to the Library, open beside a conversation
- When: the person writes "Turn this analysis into a report for the stewardship committee"
- Then: within three minutes a report exists for that conversation with at least two sections and at least one linked number; the Assistant answers in one or two sentences what it drafted, and the step of its answer links to `/conversations/<id>?report=<id>`

### S2 · Ask for a change

- Given: S1 done, the report at version 1.0.0
- When: the person writes "Shorten the summary"
- Then: the report is now at version 1.1.0, only the summary changed, and the Assistant says in a sentence what it changed

### S3 · An analysis that is not saved

- Given: an analysis that has not been saved to the Library
- When: the person asks for a report from it
- Then: no report is created; the Assistant says the analysis must be saved to the Library first

### S4 · A number that is not the analysis's

- Given: a report open
- When: the Assistant (or a tool call) writes a text with a number reference the analysis does not have, such as `{{nothing.total}}`
- Then: the tool answers an error naming the unknown reference, and the report stays at the same version with the same text

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-report-tools` | M | `02-report-service/04-save-to-library`, `02-report-service/03-resolve-references` | The seven report tools of the MCP server, delegating to the report service |
| `02-assistant-knowledge` | S | `03-assistant-reports/01-report-tools` | The reports skill, the tool list of the Assistant, and the earlier report skills corrected |
