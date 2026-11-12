# Epic 01 · The Analysis design shows how an analysis is deleted

Feature: `analysis-delete` · Status: see `state.json`

## Goal

The Analysis brief (v10) and its canvas (v28) show the decision taken on 2026-11-10: Delete in the library row's ⋯ menu, when it is not available and why, the confirmation box under the row with what is deleted, the refusal while a run is in progress and the "Used by" list. Nothing is built on a state no artboard draws (AGENTS.md rule 10).

## Why this is one testable unit

A person opens the Analysis canvas and the brief and sees the five new artboards, the walkthrough and the Decision log row; no code is needed to check it.

## Start

No stack is needed.

Open: `https://claude.ai/artifact/HPqdZsw4memrem9SJnHWx6` (Titration Analysis canvas) and `/home/andres/Helios/titration/.claude/worktrees/analysis-delete/docs/design/modules/02-analysis/brief.md`. Ready when: the canvas opens.

## Scenarios

### S1 · The canvas draws Delete

- Given: the Analysis canvas is open.
- When: the person looks for the artboards named `Library-Delete-Menu`, `Library-Delete-Published`, `Library-Delete-Box`, `Library-Delete-Run` and `Library-Delete-Used-By`.
- Then: all five exist. The menu shows Move to… and Delete in red; on a published analysis Delete is disabled with "Deprecate it first."; the box opens under the row with "Delete “ED Prolonged TAT Orders”?" and "1 version, 6 runs and 2 documents are deleted with it. This cannot be undone."; the run artboard shows "A run is in progress. Try again when it finishes."; the last one lists a report and a hook under "Used by". The library artboards have a ⋯ at the end of every row and the status filter has no "Validated".

### S2 · The brief records the decision

- Given: the brief is open.
- When: the person reads the last row of the Decision log.
- Then: it is dated 2026-11-10, version v10, names issue #167 and says: published is deprecated first; deletion is for good, documents included; refused while a run is in progress; the box under the row with the counts; "Used by" drawn now and built with Reports and Measured by; the owner rule and archiving put off (issue #169).

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-brief-and-artboards` | M | none | Generator, five artboards, brief v10, pending rows, artifacts registry |
| `02-publish-canvas` | S | `01-design/01-brief-and-artboards` | The orchestrator publishes canvas v28 and deletes the proposal canvas |
