# Ticket 04 · The two places for text in a new report

Feature: `report-studio-page` · Epic: `03-report-content-blocks` · Size: S · Depends on: `03-report-content-blocks/01-block-model`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` ("Settled by logic" 8 and 16, "Contracts fixed here") and `docs/modules/03-report/report-studio-page/brief.md` (scenario S2, section "Behaviour")
- `services/titration/Titration.Application/Reports/Pages/FirstReportText.cs`, `services/titration/Titration.Application/Reports/CreatePageReport/` (`CreatePageReportHandler.cs`, `NewPageReportFields.cs`)
- `services/titration/Titration.Tests/Reports/FirstReportTextTests.cs`, `PageReportsPersistenceTests.cs`
- `services/titration/Titration.Api/Reports/PageReportsEndpoints.cs` (the description of `CreatePageReport`)
- `apps/web/src/pages/conversation/ReportPaper.tsx`
- The block model made by ticket 01 of this epic

## Requirement

The first version of a new report holds, in this order: the place for text "Opening", every part of the analysis as the report composes them today (one block for each part of the page, in page order; a part that is only a control is left out), the place for text "For decision". The Source line comes after, as built.

The title and the sentence of each place are part of the report's first content and are written in one place on the server:

| Title | Sentence |
|---|---|
| Opening | Write an opening here, or ask the Assistant to write it |
| For decision | Write what you want the committee to decide |

Only these two places exist. The description of `CreatePageReport` in the OpenAPI document says what the first version holds.

## Acceptance

1. A report created from a saved analysis whose page has four parts answers 201 with version "1.0.0" and six blocks: the first is `kind` "place" with `title` "Opening" and `sentence` exactly "Write an opening here, or ask the Assistant to write it"; the next four are `kind` "part" in page order; the last is `kind` "place" with `title` "For decision" and `sentence` exactly "Write what you want the committee to decide".
2. The six blocks have six different ids.
3. Creating the report again with the same `X-Turn-Id` answers 200 with the same report and the same six blocks.
4. The report opened in the web shows, under the title and the "Prepared by" line, the sentence "Write an opening here, or ask the Assistant to write it"; after the last part and before the Source line, the sentence "Write what you want the committee to decide"; the Source line is the last thing on the page.

## Constraints

- AGENTS.md rule 9 vocabulary: Assistant, Conversation; never "chat". Rule 10: no place for text beyond the two drawn. Rule 20.
- The copy is exact: "Opening", "Write an opening here, or ask the Assistant to write it", "For decision", "Write what you want the committee to decide". It is the report's first content, written once on the server; the web holds no copy of it and compares nothing against it.
- No mocked data, no example data and no compared magic strings in product code.
- The composition of the parts is not changed: what #613 built stays (every part, tables included, in page order, a control-only part left out), and the refusals of `CreatePageReport` stay.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- How a place for text looks (the dashed line with the pen icon) and typing in it: epic `05-places-and-typing`.
- Writing a text in a place over HTTP (tickets `02-change-use-cases`, `03-endpoints`) or through the Assistant (`07-by-the-assistant`).
- More places, a place with no purpose of its own, removing a place: pending rows 343 and 344.
- The Source line, the header of the report and Create report: `report-from-one-analysis` (built).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- The OpenAPI document is updated for the description this ticket changes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
