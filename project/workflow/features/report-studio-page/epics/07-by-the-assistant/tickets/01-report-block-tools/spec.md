# Ticket 01 · Report tools by block

Feature: `report-studio-page` · Epic: `07-by-the-assistant` · Size: M · Depends on: `03-report-content-blocks/03-endpoints`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (sections "Contracts fixed here", "Decisions from the briefing", "Validation notes for every ticket") and `docs/modules/03-report/report-studio-page/brief.md` (scenarios S4, S7, S8; Acceptance)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- The tools to change and their tests: `services/mcp/Titration/PageReportTools.cs`, `services/mcp/Titration.Mcp.Tests/PageReportToolTests.cs`; the style of names, descriptions and the shared `change` parameter: `services/mcp/Titration/PageAnalysisTools.cs`; the client the tools call: `services/mcp/Titration/TitrationClient.cs`
- `services/mcp/README.md` (the row "Page reports (`PageReportTools`)", the paragraph on the page-report tools and their `link`, the paragraph on the forwarded headers and `X-Turn-Id`)
- The routes the tools call: `services/titration/Titration.Api/Reports/PageReportsEndpoints.cs` (prefix `/reports/pages`, `X-Turn-Id`, the error format), as left by epic `03-report-content-blocks`
- Where the Assistant's fixed tools are listed and pinned: `services/assistant/.agent/agents/assistant.md` (front matter `tools`), `services/assistant/.agent/skills/product/tool-choice/SKILL.md`, `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md` (section "Tools"), `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`
- The line of a report's version in the Conversation: `apps/web/src/shell/savedVersionLines.ts`, `apps/web/src/stores/saved-versions.ts`

## Requirement

The Assistant changes a report by its blocks. The MCP server offers, beside the existing tools of `PageReportTools.cs` and named in its style, the tools of "Contracts fixed here":

> Through the Assistant (MCP tools beside the existing `PageReportTools.cs`, named in its style): move a block, take a block out, put a part of the analysis into the report by its part id at a position, write a text at a place or over an Assistant's text (with a title). Each makes the next version with `madeWith: assistant` and the Assistant's sentence as the change. The whole-source write and the find-and-replace edit of today are replaced by these and by a write of the block list; no tool takes Markdown with `::figure` lines.

1. Move a block (use case MoveReportBlock), take a block out (TakeOutReportBlock), put a part of the analysis into the report by its part id at a position, write a text at a place or over an Assistant's text with a title (WriteReportBlockText). The write of the whole block list (`PUT …/{reportId}/blocks`) is already the existing write tool's since `03-report-content-blocks/01-block-model`, and the find-and-replace tool is already gone; this ticket adds only these four. Each takes the Assistant's sentence of what the request changes (the `change` parameter the analysis tools already share).
2. Reading a report (`titration_get_page_report`) answers its `blocks` as the contract defines them (`id`, `kind`; `part` and `title` for a part; `title`, `text`, `writtenBy` for a text; `title`, `sentence` for a place) and, in `offers`, the parts of the analysis as id, title and kind, so that a part taken out can be named and put back.
3. Each change is the report's next version, with `madeWith` `assistant` (`madeBy` stays the person's name), whose `change` is `{ "sentence": "<the Assistant's words>" }`. The writes of one request (one `X-Turn-Id`) are one version, as today.
4. The refusals of the routes reach the Assistant as a tool result that says what was not done, with the code in front as today: unknown report or block (404), not the latest version (409), first block up or last block down (409), a place taken out (409), a text written on a part (409). Nothing is written when a tool is refused.
5. The Assistant has the new tools: the `tools` front matter of `assistant.md`, the tool groups of `tool-choice` and the section "Tools" of `report-from-analysis` name exactly the report tools the MCP server lists, and the spec that pins them is updated. What the skills say beyond the names is ticket 02.
6. After a change by the Assistant the Conversation shows one line that names the report's version, "Version N of the report" (drawn: "Version 1.2.0 of the report"), and the version button of the report shows that version with the Assistant's sentence.
7. A part taken out, by hand or by the Assistant, is put back by asking: the report holds it again, once, at the position asked for.

## Acceptance

1. The Assistant's capabilities (`GET /capabilities` of the assistant service) mention `::figure` nowhere; the four new tools are shown by their effects in statements 2 to 7.
2. With a report at version 1.0.0 open, asking the Assistant to take a part out by its title leaves the report, read with `GET /reports/pages/{id}`, at version 1.1.0 without that part; every other block keeps its id and its order.
3. The newest entry of `GET /reports/pages/{id}/versions` after a change by the Assistant carries `madeWith` `assistant` and a `change` with a non-empty `sentence` and no `action`.
4. The analysis the report was made from still has the part taken out.
5. Asking to put the part back leaves the report at its next version with exactly one block of kind `part` for that part.
6. Asking to move a block to a named place leaves it there, the other blocks in their order, and the report at its next version.
7. Asking to write the opening leaves, where the place "Opening" was, a block of kind `text` with `writtenBy` `assistant`, a non-empty `title` and a non-empty `text`; the page shows it with no border and no tag "Typed by you", and the dashed line "Write an opening here, or ask the Assistant to write it" is gone.
8. After each of those requests the Conversation shows exactly one new line "Version N of the report" with the report's new version, and the version button of the report shows that version.
9. `pnpm --filter @titration/mcp test` is green and covers, for each new tool, the call it makes, its result and one refusal.

## Constraints

- AGENTS.md rule 9: Assistant, Conversation, Library; never "chat", "mapping", "import", "sync". Rule 10: no UI that is not designed; this ticket adds no control. Rule 20 binds as written.
- The contracts of the brief are fixed: the block shapes, the `change` of a version, the status codes. The tools add no rule of their own; they call the report routes and carry `X-Turn-Id`, the Organization and the user as the existing ones do, and each result carries the `link` to the report in the Conversation as today.
- Product copy, exactly: "Version N of the report" with the report's version in place of N (drawn "Version 1.2.0 of the report").
- No mocked data, no example data and no compared magic strings in product code.
- Skills and tool descriptions for the Assistant are written as capabilities, never as what it cannot do or what used to exist; never script how the Assistant answers.
- A text the Assistant writes quotes numbers of the analysis only as references to it, as today; an unknown reference is refused and nothing is written.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The use cases, the routes and the web client: epic `03-report-content-blocks`.
- The bar, the places for text and typing by hand: epics `05-places-and-typing` and `06-block-under-pointer`; the label of a version made by hand ("Edited · …", "Moved · …", "Removed · …"): `06-block-under-pointer/02-move-and-take-out`.
- What the Assistant is told about the studio and how the skills teach the blocks: ticket `02-studio-context-and-skill`.
- The + between blocks and its picker: `report-studio-add-part`. The notice of a newer analysis, Export PDF, comments: their features.
- Creating, renaming, listing versions and starting from an earlier version of a report: as built.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test`, `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test`, and, if web code changed, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `services/mcp/README.md` lists the report tools as they are.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
