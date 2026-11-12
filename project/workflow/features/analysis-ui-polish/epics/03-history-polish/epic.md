# Epic 03 · History: the Working copy row, the compact confirmation box, the count that never lies

Feature: `analysis-ui-polish` · Status: see `state.json`

## Goal

In History the Working copy row reads like the version rows: a lead, the label on one line, the status text after it. Pressing Restore opens a compact box under the head with the question, the consequence and Cancel / Restore together; Deprecate on the Publish page opens the same box in its danger tone, clear of the Publish line. The History count in the views line is right on arrival and changes as soon as a Save version succeeds, without the page reloading. Issues #33, #35 and #34 close.

## Why this is one testable unit

A person opens an analysis from the library, reads "History N" at once, saves a version from the Editor and sees N+1 without leaving the page, opens History, sees the Working copy row clean, presses Restore and reads one compact box; then on Publish presses Deprecate and reads the same box in red, separated from the Publish line.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`, in a terminal where `ANTHROPIC_API_KEY` is set (the key is never printed):

```sh
source /home/andres/Helios/titration/.claude/toolchain/env.sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
python3 /home/andres/Helios/titration/.claude/workflow/features/analysis-ui-polish/start_stack.py
```

Open: http://localhost:5174/analyses/tests-pending-at-discharge/editor. Ready when: `http://localhost:5174` answers 200 and `http://localhost:3000/health` contains `"database":"available"` (up to 3 minutes). Browser window 1440 × 900.

## Scenarios

### S1 · The count is right on arrival and reacts to Save version

- Given: the Editor of an analysis just opened from the library (History not visited in this tab)
- When: the person reads the views line, then edits block 2's code (Show code, add a line `-- check` at the end), presses Save version, types the message "polish check" and confirms
- Then: the views line said "History N" on arrival (or "History" with no number when there is no version yet); right after the save it says "History N+1"; the page did not reload (the scroll position and the open block are kept, the URL is unchanged); the head no longer says "Unsaved changes".

### S2 · The Working copy row and the Restore box

- Given: History opened
- When: the person looks at the first row, then selects a version and presses Restore
- Then: the first row reads "Working copy" on one line in the label column and "No unsaved changes" (or "Unsaved changes") after it, nothing overlapping, in light and dark; after Restore the "Open read-only" and "Restore" buttons are gone and a box at most 520px wide sits at the top of the detail with "Restore version X?", the sentence about the new version, and Cancel / Restore together at its right; Cancel brings the buttons back.

### S3 · The Deprecate box

- Given: the Publish page of a published analysis
- When: the person presses "Deprecate this analysis"
- Then: the same box appears under the Publish line with a clear gap, red border and red Deprecate button, "Deprecate this analysis?" and the sentence about scheduled runs; Cancel closes it.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-working-copy-row` | S | none | The Working copy and version rows get their lead column; the label fits |
| `02-compact-confirm-box` | M | none | `ConfirmBox` compact in `@helios/ui`; Restore under the head with the actions hidden; Deprecate 28px under the Publish line |
| `03-history-count` | M | none | The views line reads the count on arrival and refreshes it after Save version, Restore and Deprecate |
