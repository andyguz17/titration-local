# Epic 06 · Problems in the code

Feature: `code-editor-assist` · Status: see `state.json`

## Goal

While a person edits code, the editor marks what is wrong where it is wrong: a syntax error with the tool's message, or a view, column or earlier output that does not exist. The message shows on hover; Ctrl+. or a right click on the problem offers the closest name that exists and Fix with the Assistant.

## Why this is one testable unit

A person misspells a column, sees it underlined, reads why, and fixes it with one action. Nothing else is needed to check it.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py code-editor-assist up
```

Run it from the worktree `/home/andres/Helios/titration/.claude/worktrees/code-editor-assist`. Open: http://localhost:5574. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200

## Scenarios

### S1 · A column that does not exist

- Given: a Query block's code is open in an analysis
- When: the person changes a column name to one that does not exist (for example `service_line` to `service_lime`) and stops typing
- Then: the name is underlined, the line has a mark by its number, the bar says "1 problem"; hovering shows "no such column: …" and "Ctrl+. for actions"

### S2 · The actions

- Given: the same state
- When: the person presses Ctrl+. with the caret on the name, or right-clicks it
- Then: a menu shows the message, "Change to service_line" and "Fix with the Assistant"; choosing the first replaces the name and the problem disappears

### S3 · A syntax error in Python

- Given: a Compute block's code is open
- When: the person adds the line `if len(x) == 0` without the colon
- Then: the end of that line is underlined with the message "Expected `:`, found newline" and the only action is Fix with the Assistant

### S4 · Fix with the Assistant

- Given: the same state, the Assistant enabled
- When: the person chooses Fix with the Assistant
- Then: the Assistant panel opens with a new turn about that block that carries the message; when it finishes, the code is corrected, formatted, and shown as an unsaved change

### S5 · Problems never block

- Given: any block with a problem
- When: the person presses Run block
- Then: the block runs and the result or the failure is the service's, as before

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-diagnose-syntax-endpoint` | L | `02-code-service-format/01-code-tools-environment` | POST /code/diagnose: syntax problems with message and position |
| `02-diagnose-resources` | M | `06-problems-in-the-code/01-diagnose-syntax-endpoint` | Missing views, columns and earlier outputs, with a replacement |
| `03-problems-component` | M | `05-palette-and-editing-help/02-editing-help` | The editor draws problems and their actions from a list the app gives it |
| `04-problems-wired-with-actions` | M | `06-problems-in-the-code/02-diagnose-resources`, `06-problems-in-the-code/03-problems-component` | The pages ask the service after a pause and offer the two actions |
