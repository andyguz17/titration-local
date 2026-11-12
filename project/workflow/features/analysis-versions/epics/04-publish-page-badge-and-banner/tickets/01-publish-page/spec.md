# Ticket 01 · The Publish page

Feature: `analysis-versions` · Epic: `04-publish-page-badge-and-banner` · Size: M · Depends on: `03-publish-and-deprecate-in-the-service/03-publish-version`, `02-history-segment/02-history-list-and-detail`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` ("Scope": Publish page; S4; the feature folder's `brief.md` decisions 3 and 5)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md` (task views keep only the badge and Ask)
- `docs/design/modules/02-analysis/brief.md`, point 14; `docs/design/05-pending.md` rows 22 and 106 (Minor / Major removed)
- `docs/design/mockups/analysis/Publish.dc.html` (layout and copy, minus Minor / Major and the checks that are not built)
- `apps/web/src/pages/analyses/AnalysisHead.tsx`, `AnalysisViewsLine.tsx`, `routes.tsx`, History files (epic 02), `apps/web/src/stores/analyses.ts`
- `packages/ui/src/components/plan/checklist.tsx`, `list-detail/`, `tabs/segmented.tsx`

## Requirement

Route `/analyses/:id/publish`, reached from the head's Publish button (enabled for draft and published analyses; absent when deprecated). Title of the page section "Validate and publish".

- Head: the lifecycle badge and Ask only; no Save version, Publish or Run. Views line: only "‹ Back to the analysis" (to the view the person came from, Editor by default) and the parameters as read-only text.
- Left column, "Checks before publishing · N of 5 passed", a `Checklist` with five items in this order, each with its label, state (passed in the ok pair, waiting in the warn pair, failed in the danger pair) and reason, plus a link when `open` is set ("Open the editor", "Open Runs"):
  1. "Working copy saved": computed in the web: passed with reason "Version {latest}" when the store has no unsaved changes and `latestVersion` exists; waiting with "Save a version first" and "Open the editor" otherwise.
  2 to 5. The four server checks from `GET /publish-checks`, as returned.
  A "Run the checks again" button refetches.
- Right column: "Version {nextVersion}"; the sentence "Publishing makes this version the one runs and reports use. Earlier versions stay in History."; "What goes out · since {since}" (or "· first publication") with the counts and one row per `goesOut.blocks` entry in the History row style (type, title, mark, the summary or the fact line) without the diff control; a `Message` field (required, 1 to 200); the button "Publish {nextVersion}", disabled while any check is not passed with the hint "Waiting for {label of the first non-passed check}" (for example "Waiting for the last run", "Waiting for Save version", "Waiting for 1 clinical review"), busy while publishing.
- Publish calls `POST /publish` with a generated `Idempotency-Key`; on success navigates to `/analyses/{id}` (which opens the Document for a published analysis, ticket 03) and the badge reads Published. A 409 `checks_not_passed` refetches the checks and shows "The checks changed. Review them and try again." under the button; other errors show the service message there.
- The Deprecate link at the bottom right is ticket 02's; this ticket leaves the slot empty.
- Loading: skeletons. Error loading the checks: "The checks could not be loaded. {message}" with Retry; the button stays disabled.

## Acceptance

1. Given a draft with one saved version and no run, pressing Publish opens `/publish`: the head shows only the Draft badge and Ask; the views line reads only "‹ Back to the analysis"; the checklist reads "3 of 5 passed" with Working copy saved passed ("Version 0.1"), Last run succeeded waiting ("Run the analysis first", "Open Runs"), Outputs exist waiting, Clinical drafts reviewed passed, Views available passed; the right side reads "Version 1.0", "What goes out · first publication · N added"; "Publish 1.0" is disabled with the hint "Waiting for the last run".
2. Given an ok run of the latest version, "Run the checks again" turns the checklist to "5 of 5 passed" and the button enables; typing "First publication" and pressing it navigates to the analysis, which opens as a Document with the Published badge; History lists 1.0 as Published.
3. Given a published analysis and one unsaved edit, Working copy saved reads waiting "Save a version first" with "Open the editor", and the button's hint reads "Waiting for Save version".
4. Pressing the button with an empty message shows "Write what changed" on the field and sends nothing.
5. "‹ Back to the analysis" returns to the Editor.

## Constraints

- `Checklist`, `ListDetail*`, form fields and buttons from `@helios/ui`; no raw HTML, tokens only.
- No Minor / Major control, no "Tests pass" or value-set rows; nothing shown that is not computed.
- Copy as written; "Save version", never "commit".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deprecate and the banner (ticket 02), badge and Document default (ticket 03).

## Definition of done

- Tests for the task-view head, the five checks in their states, the button hint, the publish success and the two error paths pass; the existing ones still pass (update the "Publish · Arrives with versions" assertion).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
