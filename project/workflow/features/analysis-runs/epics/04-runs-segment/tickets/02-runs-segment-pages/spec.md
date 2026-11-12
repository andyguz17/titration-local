# Ticket 02 · The Runs segment pages

Feature: `analysis-runs` · Epic: `04-runs-segment` · Size: M · Depends on: `04-runs-segment/01-runs-list-and-detail-api`, `03-run-in-the-editor/04-block-error-state`

## Read first

- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" points 3 and 12, "Patterns fixed here for every module" item 5
- `docs/design/mockups/analysis/Runs.dc.html` (every label: filters, row lines, schedule line, detail head "Run · schedule · ok", the facts, output segments, buttons)
- `docs/design/mockups/design-system/components/RunMeta/README.md` (RunMeta is legacy: use the `.tn-facts` list in `ListDetail`, never both)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 8, 9 and the Contract section; `docs/design/05-pending.md` rows 15, 100, 104
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/shell/router.tsx`, `entries.ts`, `href.ts`, `apps/web/src/pages/analyses/routes.tsx`, `AnalysisPage.tsx`, `AnalysisFrame.tsx`, `AnalysisViewsLine.tsx`, `PendingButton.tsx`, `BlockOutputView.tsx` (reuse `OutputResult`), `apps/web/src/stores/analyses.ts`, `apps/web/src/services/analyses/index.ts`
- `packages/ui/src/components/list-detail/`, `item/list-row.tsx` (`ListRow*`, `RunText`, `OkText`, `DangerText`), `tabs/segmented.tsx`, `table/` ; check whether the library exports a facts list for the `.tn-facts` pattern; if not, add `Facts`, `FactsItem` in `packages/ui` with a fidelity test against the artboard

## Requirement

- Routes `/analyses/:id/runs` and `/analyses/:id/runs/:runId` render the analysis page in Runs view: the head as in the Editor; the views line segmented reads Editor | Document | Runs N (N = `counts.all`; History stays absent); below, `ListDetail` with the list on the left and the selected run on the right.
- List: the square segmented filter All N · Failed N · Previews N (Previews 0, pending row 104); one `ListRow` per run: trigger above in micro caps ("Schedule", the person's name, or "Assistant preview" never appears yet), the name "<Weekday Mon DD · HH:MM>" in the Organization's zone, the second line "<version or nothing> · <period short form Jul 1 – Sep 30> · <service line>", the outcome at the right as status text (`OkText` "ok", `DangerText` "failed", `RunText` "running"), the failed run's `reason` in red as a third line; a block run's second line starts "Block <position> · ". Selecting a row navigates to its URL; the newest run is selected when none is. At the foot the schedule line "Runs every <Weekday> at <HH:MM>, <time zone>" with Change disabled and the hint "Arrives with schedules" (pending row 15); no schedule → no line.
- Detail: head "Run · <trigger> · <status>" and the name; the buttons Compare (disabled, "Arrives with compare"), Re-run (enabled; wired in ticket 03), Pin to a report (disabled, "Arrives with reports"); the run id as small text; the facts list: Triggered by "<name>" or "Schedule, <Weekday> <HH:MM>", Started "<date time> · <N s>", Version, Data as of, Parameters "<Jul 1 – Sep 30, 2026> · <service line>", and "Re-run of <original name>" when `reRunOf`; no Value set and no used-by line (pending row 100). Then the outputs behind the square segmented control named by output name (the artboard: summary / by_provider / tail / trend), each rendered with `OutputResult` and a Download CSV button (wired in ticket 03); a failed run shows its reason in an error block above and lists the blocks with their statuses ("ok", "failed · <reason>", "Not run · stopped after block N failed"); a running run shows "Running · N s" and re-reads every second as the Editor does.
- Empty: "No runs yet." with a Run button that starts a run (the store's `startRun`) and navigates to the Editor. Loading skeletons; error "Could not load the runs." with Retry; unavailable as the Shell handles it.

## Acceptance

1. Given an ok run and a failed run, when `/analyses/tests-pending-at-discharge/runs` opens, then Runs 2 in the views line, the failed run first with trigger, name, second line, "failed" and its reason in red, All 2 · Failed 1 · Previews 0, the schedule line at the foot with Change disabled.
2. Given the ok run selected, then the head "Run · person · ok", the facts list with the five facts and correct values, the outputs segmented with `pending`, `summary`, `by_provider`, `trend`, `tail`, `top_tests` and the measures of block 9, Compare and Pin to a report disabled with their hints, Re-run enabled.
3. Given the Failed filter, then only the failed run; given Previews, an empty list with "No preview runs."
4. Given an analysis never run, then "No runs yet." and a Run button.
5. Given the page tests, then list, detail (ok, failed, running), filters, empty and error states render from a mocked store; the boundary test passes.

## Constraints

- Only `@helios/ui`; the facts list, never RunMeta; the segmented control only; tokens; sentence case; tabular figures; dark theme works (checked in epic 06).
- Copy exactly as above; vocabulary of rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Re-run and Download actions (03); changing the schedule; Compare; Pin.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and, if `packages/ui` changed, `pnpm --filter @helios/ui check`, `test`, `build` are green; the ui skill greps find nothing.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No protected health information, no secrets.
- Nothing committed; the report lists the files touched.
