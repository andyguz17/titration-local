# Epic 04 · Format in the editor

Feature: `code-editor-assist` · Status: see `state.json`

## Goal

In every page that shows the code editor for editing, a person formats the code with the Format button after Copy or with Shift+Alt+F, and sees what happened.

## Why this is one testable unit

A person opens a block's code, presses a button and watches the code change; the same in Transforms and CDS Hooks. No code knowledge needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py code-editor-assist up
```

Run it from the worktree `/home/andres/Helios/titration/.claude/worktrees/code-editor-assist`. Open: http://localhost:5574. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200

## Scenarios

### S1 · Format lays out hand-typed code

- Given: a Query block's code is open in the Editor of an analysis
- When: the person replaces the code with `select a,b from encounters where a=1 and b=2` and presses Format
- Then: the code spreads over several lines, the bar shows "Edited by you · not run yet" and Run block, and pressing Format again changes nothing

### S2 · The shortcut does the same

- Given: a Compute block's code is open
- When: the person types `x=1` on a new line and presses Shift+Alt+F
- Then: the line reads `x = 1`

### S3 · A syntax error stops Format

- Given: a Chart block's code is open
- When: the person deletes the last `}` and presses Format
- Then: the code does not change and the bar says "Not formatted · syntax error on line N" with the line marked

### S4 · The same button elsewhere

- Given: the Transforms workbench with a draft transform, and New hook in CDS Hooks
- When: the person presses Format in each
- Then: the Python is laid out; a read-only editor shows Copy and no Format

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-format-action-component` | M | `01-design-fold/02-fold-canvas-and-brief` | `CodeEditorFormat` part, shortcut and its four states in `@helios/ui` |
| `02-format-wired-in-pages` | M | `04-format-in-the-editor/01-format-action-component`, `02-code-service-format/02-format-endpoint` | The three editable editors call the service |
