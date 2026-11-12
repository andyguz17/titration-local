# Ticket 08 · Home reads analyses from the tables

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Size: M · Depends on: `01-analyses-service/04-analysis-read-and-create`, `01-analyses-service/06-clinical-draft-commands`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` (investigate first: every consumer of the Home readers)
- `docs/modules/02-analysis/analysis-workbook/brief.md`, Scope ("When `home-page` is merged ...")
- `docs/modules/01-home/home-page/brief.md` and `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md` (what Home shows and how it was sampled), `docs/design/05-pending.md` row 82
- `services/titration/Titration.Application/Home/` (`ListAttention`, `ListRecentItems`, the reader interfaces), `Titration.Infrastructure/Home/Sample*Reader.cs`, `Titration.Tests/Home/`
- `apps/web/src/stores/home.ts`, `apps/web/src/pages/home/` (consumers; they must keep working unchanged)

## Requirement

Home's answers that concern analyses come from the Analyses tables instead of the in-memory sample, with the same shapes the web already consumes:

- `ListAttention`: the row of kind "Needs review" is no longer sample data: one row per block whose `clinicalDraft` is pending (`needs-review` or `changes-requested`), with the same fields as today's sample row: what to do "Review the clinical draft", context "<analysis title> · block <position> · <block title>", the age from `acceptedAt` (or `requestedAt` when changes were requested), the action "Review", the target `{ entry: "analyses", item: <analysis id> }` and the tone the sample row used. The other sample rows (open comment, run failed, broken reference) stay as they are; the item count follows.
- `ListRecentItems`: items of kind analysis come from the `analyses` table, the four most recently updated, with title, lifecycle badge and target; the sample's non-analysis items (reports, runs) stay. Ordering follows what the sample reader did.
- When the database is not configured or unreachable the two queries answer 503 `database-unavailable` (the Home page already shows its section error with Retry; `ListUpcoming` and `DescribeSources` stay as they are and keep answering).
- The sample readers that are replaced are deleted, not kept behind a flag; their header note ("replaced by ...") is honoured. The README's Home paragraph says where the rows come from now.

## Acceptance

1. Given the seed, when `GET /home/attention`, then exactly one item mentions "Tests Pending at Discharge" with "Review the clinical draft", context "Tests Pending at Discharge · block 1 · Why pending tests at discharge matter", action "Review" and `target.entry` "analyses"; the three other sample rows are still there.
2. Given the clinical draft approved through `POST .../clinical-draft/approve`, when `GET /home/attention`, then no item mentions "Tests Pending at Discharge" and the count dropped by one.
3. Given the seed, when `GET /home/recent`, then the analysis items are the four most recently updated analyses with their lifecycle, and moving `Weekend discharges` to a folder makes it the first.
4. Given no database, when `/home/attention` or `/home/recent`, then 503 `database-unavailable`; `/home/upcoming` and `/home/sources` still 200.
5. Given the web Home page running against this service, then it renders the rows without any web change (checked by the existing web tests and by opening the page).

## Constraints

- Shapes, enums and operation ids of the Home contract do not change (the web's generated types must still compile; `pnpm --filter @titration/web check` proves it).
- One handler per query; the attention reader for drafts and the recent reader for analyses are new Infrastructure readers behind the existing Application interfaces, or new interfaces if the existing ones are per-sample.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The other Home rows and states listed in pending row 82 (they land with their modules).
- Upcoming (scheduled runs: `analysis-runs`).
- Any web change beyond none; if the web needs a change to keep rendering, stop and report.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: handler tests with fakes for the draft row and the recent ordering; endpoint tests for the 503; the web's `contract.test.ts` and `pnpm --filter @titration/web check` green.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
