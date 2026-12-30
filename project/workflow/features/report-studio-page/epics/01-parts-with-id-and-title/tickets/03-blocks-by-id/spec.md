# Ticket 03 · A block is known by its id

Feature: `report-studio-page` · Epic: `01-parts-with-id-and-title` · Size: L · Depends on: `01-parts-with-id-and-title/02-page-check-named-parts`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md` and `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` ("Precondition for /execute"; decision 4; "Settled by logic" 12, 13, 14, 14a, 15) and `docs/modules/03-report/report-studio-page/brief.md`
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md`
- GitHub issue #603 (acceptance: "No kind of a part is worked out by elimination or from the text of its markup")
- The block today: `services/titration/Titration.Domain/Analyses/Pages/PageBlock.cs`, `services/titration/Titration.Application/Analyses/WritePage/PageBlocks.cs` (`KindOf`, `KitKinds`, `Fingerprint`), `PageBindings.cs`, `PageDoor.cs`
- What stores and answers blocks: `services/titration/Titration.Application/Analyses/Pages/PageAnalysisDto.cs` (`DifferingBlockDto`), `PageAnalysisVersionDto.cs`, `PageAnalysisVersionContent.cs`, `services/titration/Titration.Application/Analyses/MarkBlockSeen/`, `services/titration/Titration.Infrastructure/Analyses/Pages/NpgsqlPageAnalysisReader.cs`, `NpgsqlPageAnalysisWriter.cs`, `StoredPageAnalysis.cs`, `services/titration/Titration.Infrastructure/Database/Migrations/049_page_analysis_block_fingerprints.sql`, `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (`GetAnalysis`, `GetAnalysisVersion`, `MarkBlockSeen`), `services/titration/openapi/titration.json`
- What the report keeps of a block (it must keep compiling and passing; its change is ticket 04): `services/titration/Titration.Application/Reports/Pages/KeptAnalysis.cs`, `FirstReportText.cs`, `PageReportResolver.cs`, `PageReportDto.cs`, `services/titration/Titration.Infrastructure/Reports/Pages/`
- Tests: `services/titration/Titration.Tests/Analyses/PageAnalysisDiffersTests.cs`, `PageAnalysisSeenTests.cs`, `PageBlockKindsTests.cs`, `PageBlockLinesTests.cs`, `PagePersistenceTests.cs`
- The web: `apps/web/src/services/titration/openapi.gen.ts` (generated: `pnpm --filter @titration/web generate`), `apps/web/src/services/analyses/index.ts`, `apps/web/src/stores/page-analysis.ts`, `page-version.ts`, `block-seen.ts`, `apps/web/src/pages/conversation/AnalysisPageFrame.tsx`, `AnalysisVersionView.tsx`, `ShownPageFrame.tsx`, `apps/web/src/artifact-frame/messages.ts`, `useArtifactFrameHost.ts`, `apps/web/src/artifact-frame/frame/page-view.tsx`, `main.tsx`
- The mark: `packages/ui/src/page/new-mark.tsx`, `new-bar.tsx`, `new-below.tsx`, `new-mark.test.tsx`, `new-bar.test.tsx`

## Requirement

A block of an analysis page is `{ id, title, kind, fingerprint, line, order }`.

1. `id` and `title` are the ones the page gives the part (the kit's `id` and `title` props, which the check of ticket 02 guarantees).
2. `kind` comes from the component used. On the wire: `text` for a `Sentence`, `number` for a `StatRow` and for a `Stat` alone at the first level, `table` for a `DataTable`, `part` for a `Part`, `control` for a control of the kit, `head` for the head of the page. The title of a lone `Stat` is its `label`; a control has an id and no title; the head is named by the kit (the writer gives it no id or title). Nothing is worked out from the markup inside a block: `KindOf` by elimination is gone, and so are the lists of HTML elements it read (`table`, `input`, `div` …). A `Part` that holds an HTML `table`, or a `button`, is a part.
3. The identity of a block is its id. The fingerprint stays, and has one use: to tell that a part changed between two versions. A version's `differs` lists a part whose id the previous version does not have, and a part whose id it has with another fingerprint; a part that only moved is not listed, and a part removed lists nothing, as today.
4. The analysis API exposes `id` and `title` on every block it answers (`differs` of `GetAnalysis` and of `GetAnalysisVersion`), in the DTOs and in the OpenAPI document; the web's generated client follows.
5. The web and the "New in version N" mark identify a part by its id: the mark sits on the part with that id in the page, and what a person has settled as seen is kept for that part: the route that marks a changed part as seen is keyed by the part's id (`PUT /analyses/{id}/versions/{number}/differs/{partId}/seen`). The fingerprint is not used to find or to name a part anywhere in the web.
6. Stored blocks carry the new fields; the migration that defines them is edited in place (everything stored is wiped on deploy).

A `style` element at the first level is not a block.

## Acceptance

1. After a page is written twice, the second time with other text inside the `Part` whose id is `by-week` and nothing else changed, `GET /analyses/{id}` answers `differs` with exactly one entry, whose `id` is `by-week` and whose `title` is the part's title; it also carries `fingerprint`, `line`, `order` and `seen`.
2. A version that adds a part lists exactly that part in `differs`, by its id and title; a version that only moves a part to another place lists nothing for it.
3. `GET /analyses/{id}/versions/{number}` answers the `differs` of that version with `id` and `title` on every entry.
4. Where the parts of an analysis are listed with their kind (what a report offers of its analysis), a `Part` that holds an HTML `table` has `kind` `part`, and a `DataTable` has `kind` `table`.
4a. `PUT /analyses/{id}/versions/{number}/differs/{partId}/seen` with the id of a part that version differs in answers 204, and the next read answers that entry with `seen` true.
5. The OpenAPI document of the service describes `id` and `title` on a differing block.
6. In the web, after the Assistant changes one part of an analysis open beside the Conversation, the mark "New in version N" is on that part, and the parts that did not change carry no mark.
7. Every part of a page drawn in the web carries its id (`data-part`), and the mark is placed by it.

## Constraints

- Brief, settled by logic 15, quoted: "The fingerprint stays only to tell that a part changed between versions (the \"New in version N\" mark); identity is the id."
- Brief, settled by logic 14, quoted: "The kind of a block is the component used (text, numbers, table, part, control); nothing is worked out from markup. A block made only of controls never goes into a report." And 14a: "The wire names of `kind` stay the ones the code has (`head`, `part`, `number`, `table`, `control`) plus `text` for a `Sentence`. The route that marks a changed part as seen is keyed by the part's id."
- The mark keeps its copy ("New in version N") and its look; this ticket changes how a part is found, not what is drawn (AGENTS.md rule 10).
- AGENTS.md rule 9 vocabulary: Assistant, Conversation; never "chat", "commit", "mapping", "import", "sync".
- AGENTS.md rule 11: reading and writing blocks stays behind the existing reader and writer interfaces; rule 12: logs carry the analysis id, the version and the block id, never a title or a page's text; rule 20: the tests state the rule (identity is the id; kind is the component) and the tests of the earlier shape are rewritten, not kept.
- No mocked data, no example data and no compared magic strings in product code: the kind of a component is read from one table kept in step with the kit's schema (`packages/ui/schemas/page-scope.v1.json`), as `KitKinds` is today.
- No migration of stored content and no reading of blocks stored in the earlier shape.
- The report keeps working on this ticket's commit: what it reads of a block compiles and its tests pass; how it references a part is ticket 04.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The report referencing a part by id, the figure's title, MCP `offers` and the skill `product/report-from-analysis`: ticket `04-report-references-by-id`.
- The page check and its problems: ticket `02-page-check-named-parts`.
- The report's content as blocks, moving and taking out: epic `03-report-content-blocks`.
- The kind a part declares for the picker of the +: `report-studio-add-part`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` too when a tool's result changes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
