# Epic 01 · Decision log

Feature: `frame-scroll` · Status: see `state.json`

## Goal

The four decisions of the briefing (the frame owns the scroll, the Conversation follows the newest text, the analysis head stays in every view and inside a block only the output scrolls, result tables are virtualized with no visible cap) are written in the Shell and Analysis briefs before anything is built, so the code that follows implements a recorded screen decision (AGENTS.md rules 3, 4 and 10). Nothing changes look, so no canvas changes and no pending row.

## Why this is one testable unit

A person opens the two briefs and reads the new Decision log rows and the sentences that describe the dock and the block output. No code, no server.

## Start

Nothing to run. Open in the worktree `/home/andres/Helios/titration/.claude/worktrees/frame-scroll`:

- `docs/design/modules/00-shell/brief.md`
- `docs/design/modules/02-analysis/brief.md`

Ready when: both files open.

## Scenarios

### S1 · The Shell brief records the scroll rule and the Conversation follow

- Given: the Shell brief in the worktree
- When: the person reads the last row of its Decision log
- Then: the row is dated `2026-11-05`, labelled `v16`, and says that the topbar never scrolls, that a list-and-detail page keeps its head while the list and the detail scroll each on its own with the detail header at the top and previous/next at the foot, that table column headers stick to the top of their scroll area, that the dock keeps its own scroll and never moves the page, and that the Conversation follows the newest text while the person is at the bottom, pauses when they scroll up, resumes at the bottom and goes to the end when they send a message; it names the `frame-scroll` briefing and issues #114, #37.

### S2 · The Analysis brief records the fixed head and the virtualized table

- Given: the Analysis brief in the worktree
- When: the person reads the last row of its Decision log
- Then: the row is dated `2026-11-05`, labelled `v5`, and says that the head, the views line and the parameters stay in Editor, Document, Runs and History; that in a block detail the head, the code when shown and the failure notice stay while only the output scrolls, with previous/next at the foot; that result tables draw only the rows in view, every row reachable by scrolling, with the data line `3,917 rows` and no visible cap; that the stored cap of 100,000 rows stays the only limit and that serving rows in windows is #116; it names the `frame-scroll` briefing and issues #114, #105.

### S3 · Nothing else in design moved

- Given: the worktree on `feat/frame-scroll`
- When: the person looks at `docs/design/05-pending.md`, `docs/design/03-artifacts.md` and `docs/design/mockups/`
- Then: none of them changed in this feature.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-brief-rows` | S | none | Decision log rows and one sentence each in the Shell and Analysis briefs |
