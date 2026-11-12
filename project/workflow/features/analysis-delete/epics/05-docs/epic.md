# Epic 05 · The testing matrix and the ROADMAP tell the truth

Feature: `analysis-delete` · Status: see `state.json`

## Goal

The manual testing matrix describes deleting an analysis as it now works (steps 4.8 and 4.13 lose their `TODO`), and the ROADMAP shows the feature as shipped and the owner rule as planned for when identity exists.

## Why this is one testable unit

A person reads two files and finds the steps and the lines; nothing runs.

## Start

No stack is needed.

Open: `/home/andres/Helios/titration/.claude/worktrees/analysis-delete/docs/testing/MANUAL_TESTING_MATRIX.md` and `/home/andres/Helios/titration/.claude/worktrees/analysis-delete/ROADMAP.md`. Ready when: both open.

## Scenarios

### S1 · The matrix has real steps

- Given: the matrix is open at T4.
- When: the person reads steps 4.8 and 4.13 and the T4 row of the summary table.
- Then: none says `TODO`. 4.8 deletes a draft from the library row menu with the box under the row and expects it gone from the library and from search; 4.13 expects a plan, one confirmation, and the analysis gone. A published analysis is covered: Delete disabled with "Deprecate it first."

### S2 · The ROADMAP moved the line

- Given: the ROADMAP is open.
- When: the person looks for "Delete an analysis".
- Then: the line is under Shipped, Analysis, dated 2026-11, with a link to #167; it is no longer under Next. A line under Next says that only the owner or an administrator deletes a draft once there is identity, linked to #169. "Last updated" names this change.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-matrix-roadmap-readmes` | S | `04-assistant/02-assistant-instructions` | Matrix T4, ROADMAP lines, the Analysis feature index |
