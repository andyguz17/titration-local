# Epic 07 · Suggestions of what exists

Feature: `code-editor-assist` · Status: see `state.json`

## Goal

While a person types where a resource goes, or on Ctrl+Space, the editor lists the resources that exist: the views of the Organization and their columns, and the outputs of earlier blocks. Nothing else is suggested.

## Why this is one testable unit

A person types `from ` in a query and picks a view from a list; types `ctx.read("` and picks an output. Visible in the page, no code knowledge needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py code-editor-assist up
```

Run it from the worktree `/home/andres/Helios/titration/.claude/worktrees/code-editor-assist`. Open: http://localhost:5574. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200

## Scenarios

### S1 · Views after from

- Given: a Query block's code is open
- When: the person types `from ` on a new line
- Then: a list titled "Views" opens under the caret with the views of the Organization, the first selected; Enter writes it; Esc closes the list and nothing is written

### S2 · Columns of a view

- Given: the same query, where the view has the alias `e`
- When: the person types `e.`
- Then: the list shows "Columns of <view>" with each column and its type

### S3 · Outputs in Python and in a chart

- Given: a Compute block after a block that produced a table, and a Chart block
- When: the person types `ctx.read("` in the first, and puts the caret inside the quotes of `"datasetId": ""` in the second and presses Ctrl+Space
- Then: the first list shows "Outputs of earlier blocks" (name, "table · block N") then "Views"; the second shows "Tables of earlier blocks"

### S4 · When views cannot be listed

- Given: the FHIR server is not reachable
- When: the person types `from `
- Then: the list shows the single line "Views are not available right now"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-suggestions-endpoint` | M | `06-problems-in-the-code/02-diagnose-resources` | GET the views with columns and the earlier outputs for a block |
| `02-suggestions-in-the-editor` | M | `07-suggestions/01-suggestions-endpoint`, `06-problems-in-the-code/03-problems-component` | The list under the caret and where it opens |
| `03-docs-and-roadmap` | S | `07-suggestions/02-suggestions-in-the-editor` | READMEs, the ui skill and ROADMAP.md say what shipped |
