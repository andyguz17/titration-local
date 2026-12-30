# Epic 01 · Boards and brief

Feature: `library-analyses-by-playbook` · Status: see `state.json`

## Goal

The boards and the briefs say what was decided on 2026-12-15: By date, a folded group, and the states inside each tab. Later epics build against them.

## Why this is one testable unit

It is verified by opening files and running the artboard check. No server is involved.

## Start

No server is needed. Run in `/home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook`: `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first`.

Open: `docs/design/mockups/conversation-first/project/`. Ready when: the folder lists `Library-By-Date.dc.html`.

## Scenarios

### S1 · By date is drawn

- Given: the project folder
- When: the person opens `Library-By-Date`
- Then: they see one list of six analyses, newest update first, with six columns and no headings

### S2 · A folded group

- Given: the project folder
- When: the person opens `Library-Folded`
- Then: the first group is its heading alone; the others show their analyses

### S3 · The states live in the tabs

- Given: the project folder
- When: the person opens the empty, no result, loading and error boards
- Then: each has the tabs Analyses and Reports and none says All

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-boards` | M | none | Four states redrawn, three new boards |
| `02-briefs-and-registry` | S | `01-boards-and-brief/01-boards` | Module brief, feature briefs, pending row, registry |
