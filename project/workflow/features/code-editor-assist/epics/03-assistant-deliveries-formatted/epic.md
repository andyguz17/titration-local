# Epic 03 · Code delivered by the Assistant arrives formatted

Feature: `code-editor-assist` · Status: see `state.json`

## Goal

Whatever door the Assistant uses to deliver code in an analysis, the code a person finds in the editor is laid out by the code service, and the seeded samples are stored laid out too.

## Why this is one testable unit

A person asks the Assistant for a chart and opens the block's code: the spec is indented. A person opens a seeded analysis: no block holds its code on one line.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py code-editor-assist up
```

Run it from the worktree `/home/andres/Helios/titration/.claude/worktrees/code-editor-assist`. Open: http://localhost:5574. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200

## Scenarios

### S1 · A chart written by the Assistant is laid out

- Given: an analysis is open in the Editor with the Assistant panel, and it has a table output
- When: the person asks "Add a line chart of the weekly pending rate" and approves the plan, then opens the new chart block and presses Code
- Then: the editor shows the spec with one property per line, indented by two spaces; line 1 is `{`; no line scrolls sideways past the editor

### S2 · What a person types is kept as typed

- Given: the same analysis
- When: the person replaces the SQL of a Query block with `select   *   from encounters` typed by hand and presses Save version
- Then: after a reload the code still reads `select   *   from encounters`, with the three spaces

### S3 · The seeded samples are laid out

- Given: a freshly seeded stack
- When: the person opens each seeded analysis and each block's code
- Then: no chart block shows its spec on a single line

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-page-tool-formats` | M | `02-code-service-format/02-format-endpoint` | `set_block_code` formats through the service before writing the draft |
| `02-mcp-tools-format` | M | `02-code-service-format/02-format-endpoint` | `titration_add_block` and `titration_save_version` format code before storing it |
| `03-seeded-samples-formatted` | S | `02-code-service-format/02-format-endpoint` | Seed sources hold laid-out code for every sample block |
