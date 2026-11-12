# Epic 05 · One palette, and editing help

Feature: `code-editor-assist` · Status: see `state.json`

## Goal

Code has the same nine colours in the editor and in read-only code, in light and dark, with the agreed blue-and-warm palette; and the editor matches brackets, closes brackets and quotes, keeps indentation and folds sections.

## Why this is one testable unit

A person looks at the same query in the editor and in an answer of the Assistant and sees the same colours; types a bracket and sees its pair; folds a section with a click.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py code-editor-assist up
```

Run it from the worktree `/home/andres/Helios/titration/.claude/worktrees/code-editor-assist`. Open: http://localhost:5574 and Storybook at http://localhost:6406 (`pnpm --filter @helios/ui dev` in the worktree, port from the slot). Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200

## Scenarios

### S1 · The same colours in the editor and in read-only code

- Given: an analysis with a Query block, in the light theme
- When: the person opens the block's code and, in the Assistant panel, an answer that contains a SQL code block
- Then: in both, keywords are blue, strings are a warm orange-brown, numbers green, `:parameters` teal, comments grey italic; nothing is bold; the dark theme shows the same roles with lighter colours and no lilac

### S2 · JSON keys differ from values

- Given: a Chart block's code is open
- When: the person looks at any line `"kind": "line"`
- Then: the key is teal and the value is the string colour

### S3 · Brackets and folding

- Given: a Chart block's code is open
- When: the person puts the caret next to a `[`, then clicks the fold control by the line number of a line that opens an object, then types `(` on a new line
- Then: the `[` and its `]` are highlighted; the section collapses into one line with a chip that says how many lines are hidden and the numbering skips; `()` appears with the caret between

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-palette-nine-roles` | M | `01-design-fold/02-fold-canvas-and-brief` | Token values, CodeMirror and Shiki on the same nine roles |
| `02-editing-help` | M | `05-palette-and-editing-help/01-palette-nine-roles` | Matching bracket, auto-closing, indentation on Enter, fold control in the marker lane |
