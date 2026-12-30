# Ticket 02 · The page check refuses a part that is not named

Feature: `report-studio-page` · Epic: `01-parts-with-id-and-title` · Size: M · Depends on: `01-parts-with-id-and-title/01-kit-id-and-title`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (Request; decision 4; "Settled by logic" 13, 14 and 14a) and `docs/modules/03-report/report-studio-page/brief.md`
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (point 5, the door of a page)
- GitHub issue #603
- The door: `services/titration/Titration.Application/Analyses/WritePage/PageDoor.cs`, `PageProblems.cs`, `PageRejections.cs`, `PageScope.cs`, `PageBlocks.cs`, `SourceText.cs`, `BiomeReport.cs`, `WritePageHandler.cs`
- The rule file that reports the JSX facts: `services/titration/Titration.Infrastructure/CodeTools/Biome/page-rules.grit`
- The kit's schema as ticket 01 leaves it: `packages/ui/schemas/page-scope.v1.json`
- The route and its error format: `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (`WritePage`), `services/titration/openapi/titration.json`
- The MCP tools that write a page and how they answer a refusal: `services/mcp/Titration/PageAnalysisTools.cs` (`titration_write_page`, the edit tool beside it, `Problems`), `services/mcp/Titration.Mcp.Tests/PageAnalysisToolTests.cs`
- Tests of the door today: `services/titration/Titration.Tests/Analyses/PageAnalysisDiffersTests.cs`, `PagePersistenceTests.cs`, `PageAnalysisVersionPerRequestTests.cs`, `PageBlockLinesTests.cs`
- The playbook pages the service ships and stores through the same door: `services/titration/playbooks/*/analyses/*/page.jsx`

## Requirement

The door of a page refuses, with the existing refusal (`page_rejected`, 422, a list of problems with line, column and message, nothing written, no version made), a page in which:

1. a block at the first level under `AnalysisPage` is not a component of the kit: markup of the page's own (a heading, a `div` of bars, a paragraph, a component the page defines) outside a `Part`;
2. a `Sentence`, a `StatRow`, a `DataTable` or a `Part` has no `id`, or no `title`;
3. an `id` is used on more than one part of the page;
4. a `Stat` alone at the first level, or a control (`Select`, `PeriodPicker`, `Button`) at the first level, has no `id` (neither needs a `title`: the title of a lone `Stat` is its `label`, and a control has none);
5. an expression at the first level can yield something that is not a kit component with its id (markup of the page's own outside a `Part`).

A `style` element at the first level is allowed and is not a block. An expression at the first level is allowed when everything it can yield is a kit component with its id. The head of the page (the `AnalysisPage` element) is named by the kit; the writer gives it no id or title.

Each problem is placed on the line of the part it is about, names the part (its `id` when it has one, otherwise the component), and says what to do in one sentence a writer can act on (give it an id, give it a title, use another id, put the markup inside one `Part` with an id and a title). The problems come with the other problems of the door, in the order of the page.

The same heading, bars and labels inside one `Part` with an id and a title are stored, as one block.

The MCP tools that write or edit a page carry these problems to the Assistant in their result exactly as they carry today's problems (`written` false, `problems`), and their descriptions say what a page needs as a capability of the page: every part has an id and a title, and the page's own markup goes inside a `Part`.

Brief, settled by logic 14a, quoted: "A `style` element at the first level is allowed and is not a block. An expression at the first level is allowed when everything it can yield is a kit component with its id; markup of the page's own yielded outside a `Part` is refused. A `Stat` alone at the first level is a block of numbers: its `id` is required there and its `label` is its title. A control (`Select`, `PeriodPicker`, `Button`) at the first level needs its `id` and no title; it never goes into a report. The head of the page (the `AnalysisPage` title) is a block the kit names itself; the writer gives it no id or title and it never goes into a report."

## Acceptance

1. A page whose `Sentence`, `StatRow`, `DataTable` and `Part` each have an `id`, unique in the page, and a `title`, and that has nothing else at the first level, is stored: `PUT /analyses/{id}/page` answers 200.
2. A page with a heading, a `div` of bars and a paragraph of labels directly under `AnalysisPage` answers 422 with `code` `page_rejected`; `problems` has at least one entry, the first on the line of the heading; its message tells the writer to put the markup inside a `Part`.
3. The same heading, bars and paragraph inside one `Part` with an id and a title answer 200, and a report made from that analysis holds exactly one block for that part.
4. A `Part` with an id and no title answers 422 `page_rejected` with a problem on its line whose message names the id and the missing title.
5. A `Sentence` with a title and no id answers 422 `page_rejected` with a problem on its line whose message asks for an id.
6. Two parts with the same id answer 422 `page_rejected` with a problem whose message names that id.
6a. A page with a `style` element, a lone `Stat` with an `id`, and an expression that yields a `Sentence` with id and title or nothing, all at the first level, answers 200.
6b. A lone `Stat` without an `id` at the first level, and a `Button` without an `id` at the first level, each answer 422 `page_rejected` with a problem on its line whose message asks for an id.
7. After each refusal the analysis has the version and the page it had before.
8. `titration_write_page` with a refused page answers `written` false and the same problems, each with its line and message; it is not a tool error.

## Constraints

- The existing contract of the refusal does not change: status 422, `code` `page_rejected`, the message of `PageRejections.Rejected`, `problems` with `line`, `column`, `message`.
- Brief, settled by logic 14, quoted: "A block of the analysis page is a kit component at the first level. Markup of the page's own at the first level outside a `Part` is refused, so a chart cannot split. The kind of a block is the component used (text, numbers, table, part, control); nothing is worked out from markup. A block made only of controls never goes into a report."
- Settled by logic, 2026-12-15 (14b of the brief): the `id` and the `title` of a block at the first level (and the `label` that is the title of a lone `Stat`) are written as text in the page. A value the server cannot read (`id={x}`) is refused like a missing one, and so is a block at the first level repeated by a list (`.map`), because it would give one id to many parts or ids nobody can read. The problem says to write each part with its own id and title. A `Part` nested inside another part is not a block and is not affected. No part is ever left out of a report in silence.
- The id keeps the form the kit's schema gives it: 1 to 40 lowercase letters, digits and hyphens, starting with a letter.
- The check reads the page from the JSX facts of the rule file, as the door does today; it does not compile or run the page, and it is not a security boundary.
- AGENTS.md rule 9 vocabulary in every message, name and log: Assistant, Conversation; never "chat", "commit", "mapping", "import", "sync". The problem messages are read by the Assistant and may reach a person: plain sentences, no internal names.
- AGENTS.md rule 11: the check stays inside the write-page door; no new use case, no new endpoint. Rule 12: logs carry ids and counts only, never the source of a page. Rule 20: tests state the rule (a part is named; a chart is one part), and the tests of the earlier shape (a block of the page's own markup with no id and no part) are rewritten.
- Skills and tool descriptions for the Assistant are written as capabilities, never as what it cannot do or what used to exist; never script how the Assistant answers.
- No mocked data, no example data and no compared magic strings in product code: component names come from the kit's schema, not from a second list.
- No migration of stored content; a shipped playbook page the check refuses is fixed in its `page.jsx`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The kit's props, the skill `product/analysis-page` and the shipped pages: ticket `01-kit-id-and-title` (a shipped page this check still refuses is reported, and fixed here only if it blocks the tests).
- A block as `{ id, title, kind, fingerprint, line, order }`, removing `KindOf`, the analysis API and the web: ticket `03-blocks-by-id`.
- The report: ticket `04-report-references-by-id` and epic `03-report-content-blocks`.
- The check the web runs before it shows a page (`apps/web/src/pages/conversation/checkAnalysisPage.ts`): unchanged.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
