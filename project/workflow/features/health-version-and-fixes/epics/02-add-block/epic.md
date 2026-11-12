# Epic 02 · Add a block from the Blocks list

Feature: `health-version-and-fixes` · Status: see `state.json`

## Goal

In the Editor of an analysis, the Blocks list ends with an "Add block" button. It opens the same choice of five block types as "Add block after" in a block's ⋯ menu, and the chosen block is appended after the last one and selected. A person no longer has to select a block first to add another (issue #42). The design records that the foot of the list holds only "Add block" (no "Ask to add" there).

## Why this is one testable unit

The entry point is the Editor of any analysis with blocks. A person sees the button, picks a type, and sees a new last row. The artboard and the brief are checked by regenerating the mockups and reading the Decision log.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py health-version-and-fixes up
```

Open: http://localhost:5274/analyses. Ready when: the library lists the Northgate analyses, among them "Tests Pending at Discharge".

## Scenarios

### S1 · Add a block from the foot of the list

- Given: "Tests Pending at Discharge" is open in the Editor and has N blocks
- When: the person clicks "Add block" at the end of the Blocks list and picks "Commentary"
- Then: a menu with exactly Commentary, Query, Compute, Chart and Measure opened; after the pick the list has N+1 rows, the new row is last, is of kind Commentary and is selected (its detail shows on the right)

### S2 · No button where blocks cannot change

- Given: the same analysis with a saved version viewed (History › a version), or a deprecated analysis
- When: the person looks at the end of the Blocks list
- Then: there is no "Add block" button

### S3 · The empty analysis keeps its five types

- Given: a new analysis with no blocks
- When: the person looks at the Blocks list
- Then: "No blocks yet" with the five type buttons, as today; picking one creates the first block

### S4 · The design says so

- Given: the regenerated Analysis artboards
- When: the person opens `docs/design/mockups/analysis/Workbook-Editor.dc.html` and reads the foot of the block list, and reads the Decision log of `docs/design/modules/02-analysis/brief.md`
- Then: the foot shows one button, "Add block"; the Decision log has a 2026-11-09 row that records it with issue #42

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-add-block-footer` | M | none | "Add block" at the foot of the Blocks list with the five-type menu, hidden when read-only or without permission |
| `02-analysis-brief-and-artboard` | S | none | The artboard generator drops "Ask to add" from the list foot; artboards regenerated; Analysis brief point 4 and Decision log |
