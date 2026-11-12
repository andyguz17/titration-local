# Ticket 01 · Analysis route, head, views line and store

Feature: `analysis-workbook` · Epic: `03-editor` · Size: M · Depends on: `02-library/01-service-and-store`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 3, "Patterns fixed here" 1, 5; `docs/design/05-pending.md` rows 22, 42
- `docs/design/mockups/analysis/Workbook-Editor.dc.html` (head, views line, segmented)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, Decisions 4 and 6, section Contract (web routes)
- `apps/web/src/shell/entries.ts`, `router.tsx`, `href.ts`, `currentPage.ts` (how routes exist today; child routes are new), `apps/web/src/stores/analyses.ts`, `apps/web/src/pages/analyses/`
- `packages/ui/src/components/page-head/`, `lifecycle-badge/`, `views-line/`, `tabs/segmented.tsx`, `button` with its disabled hint pattern (the design system README: disabled is 60 % opacity with the `disabled` attribute and a hint that says why)

## Requirement

The analysis page exists as a route of its own with its head and the store part that holds the open analysis:

- Routes under the `analyses` entry: `/analyses/:id` and `/analyses/:id/editor` render the analysis page in Editor view (`/analyses/:id/document` arrives with epic 06; until then its segment links there and the Shell shows its not-found frame). `?block=<blockId>` selects a block; `?segment=data` opens the Data segment (used by epic 05). The sidebar keeps Analyses marked; the shell's `href()` learns the child paths without the pages importing react-router (only `shell/` may).
- Store: the open-analysis part of `stores/analyses.ts`: `open` `{ status, data, error, unavailable }`, `selectedBlockId`, `segment` (`blocks` or `data`), `draftCode` (block id → text, filled by ticket 03), `openAnalysis(id)` (clears `draftCode` when the id changes), `selectBlock(id)`, `hasUnsavedChanges()`. Edits outlive a navigation inside the same analysis because the store is module state, not page state.
- Head, as drawn: `LifecycleBadge` from `lifecycle`, the title, the tag "N clinical draft" or "N clinical drafts" when `clinicalDrafts` is above zero; on the right the four drawn buttons Run, Save version, Publish and Ask rendered with the `disabled` attribute and a hover hint (`title` and `aria-describedby` on a visually hidden hint) reading "Arrives with runs", "Arrives with versions", "Arrives with versions", "Arrives with the Assistant". The "Unsaved changes" text slot next to Save version exists and is empty until ticket 03.
- Views line (`ViewsLine*`): the square segmented Editor / Document on the left (Editor pressed; Document links to `/analyses/:id/document`), on the right "Period <Jul 1 – Sep 30, 2026 style> · Service line <All or the name> · Data as of <date and time in the 2026-10-06 04:12 style>" (the design system's date format). No Runs or History segments, no parameter editing.
- Below the views line the two-column list and detail frame (`ListDetail*`) with the list head Blocks N | Data N as a square segmented control; the list and the detail bodies are filled by the next tickets (render the frame and an empty detail now).
- Loading: skeletons in the head and the list; error: the head says "Could not load this analysis." with Retry; unavailable: "The analyses service is not available. Nothing can be changed until it is back." with Retry; 404: "This analysis does not exist." with a link back to Analyses.

## Acceptance

1. Given the seeded analysis id, when `/analyses/<id>` opens, then the head shows the Published badge, "Tests Pending at Discharge" and "1 clinical draft"; four disabled buttons with the hints; the views line reads "Period Jul 1 – Sep 30, 2026 · Service line All · Data as of 2026-10-06 04:12"; Editor is pressed; the list head reads Blocks 9 | Data 7; Analyses is marked in the sidebar.
2. Given `/analyses/<id>/editor?block=<block 3 id>`, then the store's `selectedBlockId` is that id (visible once ticket 02 renders the list; here through the store test).
3. Given a Draft analysis (Pending by Weekday), then the badge reads Draft and no clinical draft tag shows.
4. Given `/analyses/nope`, then "This analysis does not exist." with the link; given the service stopped, the unavailable notice with Retry.
5. Given the boundary test, then pages still do not import react-router or services.

## Constraints

- Build only what the artboards draw; the disabled buttons follow Decision 6 and pending row 84; no Runs or History segments.
- Only `shell/` imports react-router (ADR 0013); extend `entries`/`router` the way they are built.
- Vocabulary: Save version (never commit), Assistant, data as of (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The block list and detail contents (ticket 02), code (03), commands (04, 05), Document (epic 06), Data segment contents (epic 05).
- Any working Run, Save version, Publish or Ask.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: store tests for `openAnalysis`, `selectBlock`, the clearing of `draftCode` on id change, the 503 flag; a page test for the head, the hints, the views line and the four states with a mocked store; a router test for the child paths.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
