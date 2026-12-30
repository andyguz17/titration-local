# Ticket 02 · Move, take out and write text as use cases

Feature: `report-studio-page` · Epic: `03-report-content-blocks` · Size: M · Depends on: `03-report-content-blocks/01-block-model`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (sections "Contracts fixed here", "Decisions from the briefing" 1 and 3, "Settled by logic" 8 and 9) and `docs/modules/03-report/report-studio-page/brief.md` (section "Behaviour")
- `services/titration/Titration.Domain/Reports/Pages/` and the block model made by ticket 01 of this epic
- `services/titration/Titration.Application/Reports/WritePageReportText/`, `StartFromPageReportVersion/`, `RenamePageReport/` (use cases to mirror), `services/titration/Titration.Application/Reports/Pages/` (`PageReportRejections.cs`, `PageReportResolver.cs`, `ReportReferences.cs`, `IPageReportReader.cs`, `IPageReportWriter.cs`)
- `services/titration/Titration.Infrastructure/Reports/Pages/NpgsqlPageReportWriter.cs`
- `services/titration/Titration.Tests/Reports/` (`PageReportVersionsPersistenceTests.cs`, `InMemoryReports.cs`)

## Requirement

Three use cases in the application layer, named as the action catalog names them: MoveReportBlock, TakeOutReportBlock, WriteReportBlockText. Each one that changes the report makes exactly one version, the next one, whose `change` is data: the action and the title of the block. Their rules, quoted from the feature folder's brief:

> - MoveReportBlock: […] `{ "direction": "up" | "down" }`. Next version, change `moved`. First block up or last block down: 409, no version.
> - TakeOutReportBlock: […] Next version, change `removed`. A `place` cannot be taken out: 409.
> - WriteReportBlockText: […] `{ "text": "…" }` on a `place` or a `text` block. Next version, change `edited`, the block becomes `text` with `writtenBy: person`. Same text as stored, or empty on a place: 200 with the current version, no new version. Empty on a `text` block that came from a place: the block becomes that `place` again, next version, change `edited`. Empty on a `text` block that did not come from a place: the block is taken out, next version, change `removed`. On a `part` block: 409.
> - A `place` has no bar: MoveReportBlock on a `place` is 409 (it changes position only when a neighbour moves across it). Taking out a `text` block that came from a place (typed there or written there by the Assistant) brings that `place` back in its position: next version, change `removed`.
> - Every change applies to the latest version of the report (no route carries a version). Success: 200 with the report as its GET returns it. Unknown report or block: 404.

1. MoveReportBlock changes the block's place with its neighbour in the given direction; no other block changes place. A `part` and a `text` block move; a `place` does not (409), and changes position only when a neighbour moves across it.
2. TakeOutReportBlock removes the block from the report only. The analysis, its page and its versions are not touched. A `part` block and a `text` block can be taken out; taking out a `text` block that came from a place brings that place back in its position, with its title and sentence; the last part can be taken out, so a report with text and places only is valid.
3. WriteReportBlockText keeps the block's `id` and `title`. Written on an Assistant's text it makes the block `writtenBy: person`. A text block that came from a place and is written empty becomes that place again, with its title and sentence, and the version's change is `edited` with that title.
4. A text block that did not come from a place and is written empty is taken out; the version's change is `removed` with its title.
5. The version of a change by hand carries `madeBy` (the person's name, as today), `madeWith` `person` and `change` `{ "action": …, "title": <title of the block> }`.

## Acceptance

1. Moving a block that is neither first nor last up makes the next version (the second number moves by one); the block and the one above it have changed places and every other block is where it was; the version's `change` is `{"action":"moved","title":"<the block's title>"}` and its `madeWith` is "person". Down does the same with the block below.
2. Moving the first block up, the last block down, or a `place` in either direction is refused with 409 and the report keeps its version. A block moved across a place changes places with it.
3. Taking out a `part` block makes the next version without that block, the other blocks in the same order, with `change` `{"action":"removed","title":"<the block's title>"}`; the analysis has the same version number as before and still has the part.
4. Taking out a `place` is refused with 409 and the report keeps its version.
5. Writing a text on a `place` makes the next version; the block has the same `id`, `kind` "text", the text as written, `writtenBy` "person" and the place's title; the `change` is `{"action":"edited","title":"<the block's title>"}`.
6. Writing the same text again answers success with the current version and makes none. Writing an empty text on a `place` answers success with the current version and makes none.
7. Writing an empty text on a `text` block that came from a place makes the next version; the block is `kind` "place" again with the same `id`, title and sentence; the `change` is `edited` with that title.
8. Writing a text on a `part` block is refused with 409 and the report keeps its version.
9. Taking out a `text` block that came from a place makes the next version with that `place` in its position (same `id`, title and sentence), `change` `removed` with its title. Taking out a `text` block that did not come from a place makes the next version without it, `change` `removed` with its title.
10. A report or a block that does not exist is refused with 404.
11. Writing an empty text on a `text` block that did not come from a place makes the next version without that block; the `change` is `{"action":"removed","title":"<the block's title>"}`.

## Constraints

- AGENTS.md rule 9 vocabulary: Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import", "sync". Rule 20: a test that contradicts the new rules changes in the same change.
- The rules quoted above are not extended. The closed set of actions is exactly `edited`, `moved`, `removed`.
- `change` is data. No sentence is stored for a change by hand and nothing compares sentences.
- No mocked data, no example data and no compared magic strings in product code.
- A text is plain paragraphs; numbers of the analysis appear in it only as references to the analysis, checked as the report's text is checked today.
- Taking a block out never writes to the analysis.
- The refusals use the report routes' error format (`RequestRejectedException` with a stable code, as `PageReportRejections.cs` does).
- Concurrent changes to one report each make their own version; no number is used twice.
- No protected health information in logs: ids, versions, the action and counts only, never titles or text.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The HTTP routes, OpenAPI and the web client (ticket `03-endpoints`).
- The changes through the Assistant (move, take out, put a part back, write a text with a title): `07-by-the-assistant/01-report-block-tools`.
- Putting a part back with the +: `report-studio-add-part`.
- The page: typing, the bar, the version button's label (epics 05 and 06).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
