# Ticket 02 · Library page

Feature: `analysis-workbook` · Epic: `02-library` · Size: M · Depends on: `02-library/01-service-and-store`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md` (the export mapping table, the grep checks)
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 1 and "Patterns fixed here" 1, 2; `docs/design/05-pending.md` rows 42, 48
- `docs/design/mockups/analysis/Main.dc.html` (the page to implement)
- `apps/web/src/pages/analyses/AnalysesLanding.tsx` and `routes.tsx`, `apps/web/src/pages/home/` (how a page reads stores), `apps/web/src/stores/analyses.ts`
- `packages/ui/src/components/list-detail/`, `list-search/`, `table/`, `lifecycle-badge/`, `page-head/`, `tabs/segmented.tsx`

## Requirement

`/analyses` replaces the landing placeholder with the library of `Main.dc.html`, built from `@helios/ui` parts and store reads:

- Page head as drawn (title "Analyses", its lede, the New analysis button that leads to `/analyses/new`; the page exists in epic 04, the link may 404 until then).
- Left: `ListSearch` over folders and analyses; "Folders N" label with New folder (the button renders in this ticket, acts in the next); the list rows: Unsorted first with "N analyses", then the folders with their counts; the selected one marked `aria-current`.
- Right, for the selected folder: the folder head "<name> · N analyses · kept by <owner> · also here: <reports> reports and <hooks> hook use these analyses" (Unsorted: the drawn explanatory text instead; zero counts omit the "also here" part; singular and plural as drawn); Rename and "Ask about this folder" are not rendered (Rename is not in scope, Ask arrives with the Assistant: Decision 6, absent because they are not disabled buttons of this page's features). The status filter as the square segmented control: All N · Draft N · Validated N · Published N · Deprecated N (a zero count still shows the segment, as drawn); the table with columns Analysis (title and the one-line description under it), Status (`LifecycleBadge`), Owner, Updated (relative: "2 h ago", "Yesterday", "4 days ago", "1 week ago", else the date), sorted as the service sends. A row's title links to `/analyses/<id>`.
- Search narrows both lists at once, case-insensitive, on folder name, analysis title and description; the counts in the folder list follow the search.
- Loading: list and table skeletons in place; no spinner over the page. Error and unavailable states arrive with the next ticket (render nothing special yet beyond keeping the head).
- Dark follows the tokens; nothing page-specific.

## Acceptance

1. Given the seed, when `/analyses` opens, then the left list reads Unsorted "2 analyses", Antimicrobial stewardship "1 analysis", Emergency department "1 analysis", Pending at discharge "5 analyses", Point of care "1 analysis", Readmissions "1 analysis", with Antimicrobial stewardship selected.
2. Given "Pending at discharge" selected, then the head, the filter counts (5, 2, 1, 2, 0) and the five rows match S1 of the epic; "Tests Pending at Discharge" shows the Published badge and "Maya Okafor".
3. Given the filter "Draft" pressed, then two rows remain (Pending by Weekday, ED Prolonged TAT Orders); "All" restores five.
4. Given "riverside" typed in the search, then the folder list keeps only Pending at discharge (with "1 analysis") and the table only "Pending Tests · Riverside"; clearing restores.
5. Given the skill's grep checks, then no hex colour and no hand-written `<button>`, `<input>` or `<table>` in `apps/web/src/pages/analyses/`.

## Constraints

- Build only what `Main.dc.html` draws; a state with no artboard gets a pending row, not an improvisation (rule 10).
- `@helios/ui` parts only; a missing part is fixed in `packages/ui`, never restyled in the app.
- Square segmented control for the filter (`Segmented*`); list and detail layout; no cards; no modal.
- Vocabulary: rule 9 and pending row 42.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New folder action, Move to…, empty, error and unavailable states (next ticket).
- Rename folder, Ask about this folder.
- The analysis page itself.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: a page test with a mocked store for the list, the head, the filter and the search.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
