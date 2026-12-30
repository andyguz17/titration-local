# Epic 01 · Design fold

Feature: `library-page` · Status: see `state.json`

## Goal

The Library boards and the Library brief say what was decided in the briefing of 2026-12-07, so the page is built against drawings, not against a conversation.

## Why this is one testable unit

It is verified by opening files: the regenerated artboards pass the artboard check and the brief, the pending file and the canvas registry carry the decisions.

## Start

No server. Work in `/home/andres/Helios/titration/.claude/worktrees/library-page`.

Open: `docs/design/mockups/conversation-first/project/`. Ready when: the folder lists `Library.dc.html`.

## Scenarios

### S1 · The list board

- Given: the folder above
- When: the person opens `Library.dc.html` in the canvas after the analyst republishes it
- Then: four analysis rows, columns Name, Data, Owner, Updated, no Status column, no order control, Reports disabled, All 4 and Analyses 4

### S2 · The four states

- Given: the same canvas
- When: the person looks at the Library row
- Then: boards for Empty, No result, Loading and Error follow L1 and L2, with the copy of the feature brief

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-library-boards-and-brief` | M | none | Generator, boards, Library brief, pending rows, canvas registry |
