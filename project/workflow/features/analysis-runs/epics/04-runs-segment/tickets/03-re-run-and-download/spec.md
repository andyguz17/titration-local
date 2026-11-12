# Ticket 03 · Re-run and Download CSV

Feature: `analysis-runs` · Epic: `04-runs-segment` · Size: M · Depends on: `04-runs-segment/02-runs-segment-pages`

## Read first

- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 12; `docs/design/mockups/analysis/Runs.dc.html` (Re-run, Download CSV)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 6, 8 and the Contract section
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/analyses/` (the Runs pages of ticket 02), `apps/web/src/stores/analyses.ts` (`startRun`, the one-second re-read), `apps/web/src/services/analyses/index.ts`, `apps/web/src/services/http/client.ts` (how a binary or text download is fetched; the page never calls HTTP)

## Requirement

- Re-run: pressing it posts `ReRun` with a fresh `Idempotency-Key`, navigates to the new run's URL, the new run appears first in the list as "running" with the person's name as trigger and the original parameters on its second line, the list and the detail re-read every second while it runs (reusing the Editor's mechanism), and when it finishes the detail shows "Re-run of <original name>" in the facts; a 409 shows "A run is already in progress" in the detail head and leaves the page as it is; a 503 shows "Data is not available".
- Download CSV: on every table, measures or chart output of a run detail; the store fetches the CSV through the service layer and the page hands it to the browser as a file named as the service's `Content-Disposition` says; while fetching the button shows its pending state; a failure shows "Could not download this output." under the button.
- The Runs count in the views line and the Editor's results follow the new run (the analysis is re-read when the run finishes, as the Editor does).

## Acceptance

1. Given the period changed to Aug 1 – Sep 30 after an ok run, when Re-run is pressed on that run, then the URL changes to the new run, it is first in the list reading "running" with the second line still "Jul 1 – Sep 30", it reaches "ok" without a reload, and its facts show "Re-run of <name of the original>".
2. Given a run in progress, when Re-run is pressed on another run, then "A run is already in progress" appears and no navigation happens.
3. Given the `pending` output shown, when Download CSV is pressed, then the browser downloads `tests-pending-at-discharge_<run id>_pending.csv` with the nine column names on the first line and one line per row.
4. Given the `summary` output, then the file's first line is `name,value,unit`.
5. Given the store tests, then Re-run posts with an idempotency key and starts the re-read; download calls the service and resolves the filename.

## Constraints

- Pages never call HTTP; downloads go through the service layer; only `@helios/ui` buttons with the pending pattern.
- Vocabulary: Re-run, Download CSV (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Compare, Pin to a report; schedules.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; the ui skill greps find nothing.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No protected health information, no secrets.
- Nothing committed; the report lists the files touched.
