# Epic 04 · The documents describe the page that exists

Feature: `tasks-page` · Status: see `state.json`

## Goal

The roadmap, the manual testing matrix and the READMEs describe the Tasks page as this feature leaves it, name the Tasks features the way `docs/modules/07-tasks/README.md` does, and carry no link to a brief that no longer exists.

## Why this is one testable unit

It is verified by reading files: the lines about Tasks in `ROADMAP.md` and `docs/testing/MANUAL_TESTING_MATRIX.md`.

## Start

No server is needed. Read the files in `/home/andres/Helios/titration/.claude/worktrees/tasks-page`.

Open: `ROADMAP.md` and `docs/testing/MANUAL_TESTING_MATRIX.md` in the worktree. Ready when: the files open.

## Scenarios

### S1 · The documents

- Given: the feature is built
- When: the person reads the Tasks lines of `ROADMAP.md` and procedure T9 of the matrix
- Then: the roadmap has a dated line for the Tasks page in the conversation-first design and no link to `tasks-assistant/brief.md`; T9 has no step about Mine or Team and has steps for the rows, Details, Where it comes from and Open at this passage

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-roadmap-matrix-readme` | S | every ticket of epics 01 to 03 | ROADMAP, the matrix's T9, READMEs |
