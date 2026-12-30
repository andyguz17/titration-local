# Epic 01 · Design and decisions

Feature: `study-resources` · Status: see `state.json`

## Goal

The boards approved on the proposal canvas are in the repository as the Study boards of the conversation-first canvas, and the documents say what is built: the design brief of Study, the feature brief `study-resources`, its row in the roadmap and the amended decision on the Study record.

## Why this is one testable unit

A person opens the generated boards and the documents and reads the same thing the briefing agreed; nothing needs a running stack.

## Start

No stack is needed. Work in the worktree `/home/andres/Helios/titration/.claude/worktrees/study-resources`.

## Scenarios

### S1 · The boards are generated from the repository

- Given: the worktree on `feat/study-resources`
- When: the generator of the conversation-first boards is run and `check_dc.py` checks the folder
- Then: seven Study boards hold "What it made and used", the board `Study-Resource` exists, and the check reports no error

### S2 · The documents agree

- Given: the worktree
- When: `ROADMAP.md`, `docs/modules/13-study/README.md` and `docs/modules/13-study/study-resources/brief.md` are opened
- Then: the roadmap has a row for `study-resources` linked to issue #780, the module lists the feature, and the brief has scenarios for what was made and used, the page of one view and flags by an agent and by hand

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-study-boards` | M | none | The Study boards with what was made and used, and open flags |
| `02-briefs-roadmap-adr` | M | none | The feature brief, its roadmap row and the amended decision |
