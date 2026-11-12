# Ticket 02 · Deprecate, the banner and the read-only analysis

Feature: `analysis-versions` · Epic: `04-publish-page-badge-and-banner` · Size: M · Depends on: `03-publish-and-deprecate-in-the-service/04-deprecate-analysis`, `04-publish-page-badge-and-banner/01-publish-page`, `02-history-segment/04-confirm-box-in-ui`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` (S5; "States"; the feature folder's `brief.md` decisions 7 and 11)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "States" (Deprecated); `docs/design/05-pending.md` row 110 (the banner is undrawn)
- `apps/web/src/pages/analyses/` (Publish page from ticket 01, `AnalysisHead.tsx`, `AnalysisScaffold.tsx`, `AnalysisDefaultPage.tsx`, the read-only Editor state from epic 02 ticket 03, History, Runs, library `AnalysesLanding.tsx`)
- `packages/ui/src/components/confirm-box/`, `alert/alert.tsx`, `notice-bar/`

## Requirement

- On the Publish page of a published analysis, under the button, the quiet link "Deprecate this analysis". Pressing it replaces the right column's button area with a `ConfirmBox` (tone danger): "Deprecate this analysis?" and "Scheduled runs stop and every view shows the notice. Reports that cite its versions keep working.", confirm "Deprecate". Confirm calls `POST /deprecate` with a generated `Idempotency-Key`; on success navigates to `/analyses/{id}` (the Document). Errors show in the box. The link is absent for a draft.
- Every view of a deprecated analysis (Document, Editor, Runs, History, and the Publish route if typed) shows a band directly under the page head: "Deprecated on {date} by {deprecatedBy}" with the date in the Organization's zone as "Oct 23, 2026". Use the existing page-level band from `@helios/ui` (`Alert` in its neutral or warn tone); if none fits the page width, add `PageBand` to `packages/ui` and say so in the report.
- Read-only everywhere: the head shows the badge, Ask and the title only (Save version, Publish, Run absent); the Editor behaves as the read-only state of epic 02 ticket 03 for the current blocks (no typing, no block actions, no parameter editing) with the band instead of the version band; History shows no Restore and the Working copy row reads "Read only · deprecated"; Runs shows no Re-run and no Run; the Publish route redirects to the Document.
- The library row's status reads Deprecated (ticket 03 maps the badge; this ticket makes sure the row and its filter, if any, show it).

## Acceptance

1. Given a published `pending-by-weekday` on `/publish`, the link "Deprecate this analysis" is present; pressing it shows the box with the copy above; Cancel closes it.
2. Confirming navigates to the Document with the band "Deprecated on {today} by {name}" under the head and the Deprecated badge; the head has no Save version, Publish or Run.
3. The Editor, Runs and History of that analysis show the same band; in the Editor typing does nothing and no block actions exist; in History Restore is absent; in Runs Re-run is absent; `/publish` redirects to `/analyses/{id}`.
4. Given a draft analysis's Publish page, there is no Deprecate link.
5. The library lists the analysis with the status Deprecated.

## Constraints

- `ConfirmBox` and the band from `@helios/ui`; no dialog, no hex, no raw HTML.
- Copy as written; "Deprecated", never "archived" or "retired" in the UI.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Re-enabling (pending row); a "Replaced by" link (pending row).

## Definition of done

- Tests for the link, the box, the navigation, the band on each view, the absent actions and the redirect pass; the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` if touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
