# Ticket 02 · What the Assistant knows about the studio

Feature: `report-studio-page` · Epic: `07-by-the-assistant` · Size: S · Depends on: `07-by-the-assistant/01-report-block-tools`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (sections "Understanding", "Decisions from the briefing", "Settled by logic", "Contracts fixed here") and `docs/modules/03-report/report-studio-page/brief.md` (sections "Behaviour" and "Acceptance", scenarios S1 to S8)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `services/assistant/.agent/README.md` (Contribute, Index of skills), `services/assistant/.agent/skills/TEMPLATE.md`
- The skill of a report made from an analysis: `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md`
- The other report skills of the area, read for coherence: `services/assistant/.agent/skills/pages/page-report-editor/SKILL.md`, `pages/page-report-document/SKILL.md`, `pages/page-reports/SKILL.md`, `services/assistant/.agent/skills/blocks/report-section/SKILL.md`; the guide of the page the studio is on: `services/assistant/.agent/skills/pages/page-conversation/SKILL.md`
- The orchestrator: `services/assistant/.agent/agents/assistant.md` (section "Writing a report")
- The turn context: `services/assistant/src/conversation/turn-context.request.ts`, `services/assistant/src/conversation/turn.ts`; what the web sends with a report open: `apps/web/src/pages/conversation/ConversationPage.tsx`
- The spec that pins the knowledge files: `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`
- The tools as ticket 01 left them: `services/mcp/Titration/PageReportTools.cs`, `services/mcp/README.md`

## Requirement

When a report is open beside the Conversation, the turn context and the report skills tell the Assistant what the studio is and how a report is changed by blocks. It gets facts, tools and limits; its wording and its choices are its own.

1. What the studio is, as facts of the product: the page on the right is the report as it prints; the person types in the places for text; pointing at a block shows where it comes from and lets them move it up, move it down or take it out of the report; taking a part out removes it from the report and never from the analysis, and a part taken out can be put back by asking; every change, by hand or by the Assistant, is the report's next version; text the person typed carries the tag "Typed by you".
2. What a report holds: an ordered list of blocks, each with an id that stays across versions: a part of the analysis (its part id and title), a text (title, text, written by the person or by the Assistant), a place for text (title and sentence). The places a new report has are "Opening" and "For decision".
3. How the Assistant changes it: by the block tools of ticket 01 (move a block, take one out, put a part of the analysis in by its id at a position, write a text at a place or over a text of its own, with a title; write the block list), each with its sentence of what the request changes; one request is one version. A text quotes numbers of the analysis only as references to it.
4. The turn context of a turn sent with a report open tells the Assistant the report is open in the Report studio, beside the item `{kind: "report", id, label, version: {open, newest}}` it already carries.
5. The skills name only report tools that exist, and `agent-knowledge-files.spec.ts` pins what this ticket writes.

## Acceptance

1. `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md` names the Report studio, the places for text, moving a block and taking a part out of the report, and stays under 150 lines with its frontmatter (`name`, `description`, `kind: product`).
2. Every `titration_…` tool that skill names is in the Assistant's capabilities (`GET /capabilities` of the assistant service); it holds no `::figure`.
3. The report skills and the section "Writing a report" of `assistant.md` hold none of "no longer", "used to", "formerly", "previously", "anymore".
4. `pnpm --filter @titration/assistant test` is green, with a test that pins the studio in the skill and one that covers the turn context of a report open in the studio.
5. With a report open, asking the Assistant what can be done on the page ends in an answer; the report keeps its version and the Conversation gets no "Version N of the report" line.
6. With a report open, asking the Assistant to write what the committee should decide, saying the proposal, leaves a text of the Assistant where the place "For decision" was, as the report's next version, shown on the page with no border and no tag "Typed by you".

## Constraints

- AGENTS.md rule 9: Assistant, Conversation, Library, Plan; never "chat", "mapping", "import", "sync". Rule 10: no UI that is not designed; this ticket adds none. Rule 20 binds as written.
- Skills and tool descriptions for the Assistant are written as capabilities, never as what it cannot do or what used to exist; never script how the Assistant answers. No list of "when the person says X, do Y", no fixed wording of an answer, no fixed titles for the texts it writes.
- Product copy, exactly, where the skill quotes the page: "Report studio", "Typed by you", "From the analysis", "Written by the Assistant", Move up, Move down, Take out of the report, "Write an opening here, or ask the Assistant to write it", "Write what you want the committee to decide".
- The contracts of the brief are quoted as they are: block kinds `part`, `text`, `place`; `writtenBy` `person` or `assistant` on a text; `madeWith` `assistant` on a version the Assistant made.
- No mocked data, no example data and no compared magic strings in product code.
- The orchestrator stays generic: the knowledge is in the skill, loaded on demand. The skill template's limits hold (under 150 lines, essentials first, one fact per line).
- No person, hospital or customer name other than Northgate Health.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The MCP tools and their names in the tool lists: ticket `01-report-block-tools`.
- The + between blocks and what the Assistant is told about it: `report-studio-add-part`.
- The composer's lines and the label "Report studio" on screen: epic `04-studio-frame`.
- The skill `analysis-page` and how a page's parts carry an id and a title: `01-parts-with-id-and-title/01-kit-id-and-title`; parts by id in `report-from-analysis`: `01-parts-with-id-and-title/04-report-references-by-id`.
- The earlier report pages (Editor, Document, Reports) beyond keeping their skills coherent with the tools that exist.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green; if web code changed, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` too.
- The index of `services/assistant/.agent/README.md` says what each skill touched now covers.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
