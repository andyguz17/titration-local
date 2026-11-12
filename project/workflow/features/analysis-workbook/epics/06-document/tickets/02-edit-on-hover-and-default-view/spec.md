# Ticket 02 · Edit on hover and the default view

Feature: `analysis-workbook` · Epic: `06-document` · Size: S · Depends on: `06-document/01-document-view`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 7
- `docs/design/mockups/analysis/Workbook-Document.dc.html` (Edit on hover)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract (web routes: Document for a published analysis, Editor for a draft)
- `apps/web/src/pages/analyses/`, `apps/web/src/shell/router.tsx`, `apps/web/src/stores/analyses.ts`
- `packages/ui/src/components/document-view/document-view.tsx` (the section's hover action slot)

## Requirement

- Edit on hover: each `DocumentSection` shows the drawn "Edit" action on hover and on keyboard focus; pressing it navigates to `/analyses/:id/editor?block=<blockId>`, which selects that block (epic 03's rule).
- Default view: `/analyses/:id` renders the Document when `lifecycle` is `published`, `validated`, `hook-enabled` or `deprecated`, and the Editor when it is `draft`; the URL stays `/analyses/:id` (no redirect), the segmented control shows the pressed view and switches between `/analyses/:id/editor` and `/analyses/:id/document`. The library's row links keep pointing at `/analyses/:id`.
- The browser's back button returns from the Editor to the Document and the other way.

## Acceptance

1. Given the Document of the seeded analysis, when the "Weekly pending rate" section is hovered, then an "Edit" action shows; pressing it opens the Editor with block 6 selected and the URL `/analyses/<id>/editor?block=<block 6 id>`.
2. Given `/analyses/<TPAD id>`, then the Document shows; given `/analyses/<Pending by Weekday id>`, then the Editor shows; given a Validated analysis (Send-out Results After Discharge), the Document.
3. Given the Document, when Editor is pressed in the segmented control, then the Editor shows with the URL `/analyses/<id>/editor`; Back returns to the Document.

## Constraints

- Only `shell/` imports react-router; the page asks the shell for navigation the way other pages do.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A viewer-only landing (no roles: Decision 2).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: page tests for the hover action's target and the default view per lifecycle.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
