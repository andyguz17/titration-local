# Ticket 01 · The Working copy row fits its label

Feature: `analysis-ui-polish` · Epic: `03-history-polish` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 15)
- `.agents/skills/ui/SKILL.md`
- `docs/design/mockups/analysis/History.dc.html` (as epic 01 leaves it): the rows draw a lead icon (a dot for the working copy, the save icon for versions, the spark for the version the Assistant prepared), the label, the message and the meta
- `apps/web/src/pages/analyses/VersionList.tsx` (`WorkingCopyRow`, the version rows), `versions.ts` (`workingCopyText`, `versionTitle`), `packages/ui/src/components/list-detail/list-detail.tsx` (`listDetailItemVariants` default grid `22px 1fr auto`, `ListDetailItemLead`, `ListDetailItemKind`)
- Tests: `apps/web/src/pages/analyses/HistorySegment.test.tsx`, `versions.test.ts`
- `.claude/workflow/features/analysis-ui-polish/brief.md`, decision 2

## Requirement

Every row of the History list gets its lead column, so the kind label lands in the text column as the design draws it: the Working copy row leads with a 14px dot icon, a version row with the save icon, a version whose message says it was prepared by the Assistant with the spark icon (icons from `@helios/ui/icons`, `ListDetailItemLead`). "Working copy" stays the label text (pending row 109 decides the title and the meta; nothing else changes). The label renders on one line and never overlaps the title, in light and dark, at the default list width.

Tests: `HistorySegment.test.tsx` gains `the working copy row has a lead before its label` (the lead element precedes the kind element inside the row).

## Acceptance

1. In History the Working copy row shows a lead icon, then "Working copy" on a single line, then the title "No unsaved changes" (or "Unsaved changes") below it, not overlapping; the version rows show their lead icon and number the same way.
2. The row still links to the working copy and the version rows to their versions; the search and the selection are unchanged.
3. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.

## Constraints

- The library's grid is not changed; the page supplies the lead the grid expects.
- Vocabulary: "Working copy", "Save version".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The detail of the working copy (`VersionDetail.tsx`), the Restore box (ticket 02), the count (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
