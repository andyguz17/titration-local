# Ticket 02 · What the Assistant knows about reports

Feature: `report-artifact` · Epic: `03-assistant-reports` · Size: S · Depends on: `03-assistant-reports/01-report-tools`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 1, 2, 5, 7 and the Givens) and `docs/modules/03-report/report-artifact/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `services/assistant/.agent/README.md` (Contribute, Index of skills), `services/assistant/.agent/skills/TEMPLATE.md`
- The model skill: `services/assistant/.agent/skills/product/analysis-page/SKILL.md` (sections "Versions", "Avoid", "Check")
- The skills to correct: `services/assistant/.agent/skills/blocks/report-section/SKILL.md`, `services/assistant/.agent/skills/pages/page-report-editor/SKILL.md`, `services/assistant/src/conversation/commands/selection-commands.ts`
- Where the Assistant's tools are named: `services/assistant/.agent/agents/assistant.md` (front matter `tools`, sections "Writing a report" and the one on links), `services/assistant/.agent/skills/product/tool-choice/SKILL.md`
- The tests that pin them: `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`, `agent-library.spec.ts`, `services/assistant/src/conversation/commands/command-run.spec.ts`, `services/assistant/src/conversation/send-turn/turn-runner.spec.ts`
- How a tool's link reaches the turn: `services/assistant/src/conversation/infrastructure/strands-event-mapper.ts` (`mcpLinkIn`)
- The tools themselves: `services/mcp/README.md` and ticket `01-report-tools`

## Requirement

The Assistant knows how to make and change a report from a saved analysis, with tools, data and context and no script of behaviour per scenario: it decides the sections and the wording itself.

1. A new product skill `report-from-analysis` at `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md`, copied from `skills/TEMPLATE.md`, kind `product`, `name` equal to the folder, a one-line `description` saying when to load it (the person asks to turn an analysis into a report, or to change, save or read a report), under 150 lines in every flag state, essentials in the first 20 lines, English, product vocabulary. The name does not start with `page-` (the orchestrator's page guides are exactly the skills that do). It states, one fact per line:
   - What a report is: a document of a title, sections and figures, made from one analysis; it belongs to its Conversation until it is saved to the Library.
   - A report is made only from an analysis saved to the Library, and stays on the version of the analysis it was made from; nothing moves it. When the analysis is not in the Library, the creation is refused with the code `analysis-not-in-library`: the Assistant says the analysis must be saved to the Library first and creates nothing (it does not save the analysis on its own; saving stays for when the person asks).
   - The text format: Markdown; `{{name.field}}` is the field of the first row of the calculation `name`'s result and `{{name.field#N}}` row N (1-based); a figure is a line `::figure <block> · title "…"` with `<block>` the fingerprint (64 hexadecimal characters) of a block listed by `titration_get_page_report` in `offers.blocks`; a section still to be written is a line `::to-write "…"`.
   - Every number that comes from the analysis is written as a reference and never typed, and only calculations and fields listed in `offers` exist; an unknown reference is refused with `unknown-reference` and nothing is written. A report is created with no text; `titration_create_page_report` makes it and `titration_write_page_report` writes its first text, which is version 1.0.0 (a report never written cannot be saved: `report-not-written`).
   - Each write or edit is the next version of the report by itself (the first text is 1.0.0, then 1.1.0, ...); saving adds no version and is done only when the person asks, with `titration_save_report_to_library`. The Conversation shows "Version 1.1.0" lines (not for 1.0.0) and "Saved to the Library" on its own, so the Assistant never writes those lines.
   - What it reads of the open report: when a report is open beside the Conversation, the turn context carries an item `{kind: "report", id, label, version: {open, newest}}` (`open` and `newest` are ordinal places in the report's list of versions, the first version being place 1); the Assistant reads that item (the skill names it) as the report the person means, and `version.open` differing from `version.newest` means an earlier version is open.
   - The tools: `titration_create_page_report`, `titration_get_page_report`, `titration_write_page_report` (the whole text), `titration_edit_page_report` (one passage), `titration_save_report_to_library`, `titration_list_report_versions`, `titration_start_from_report_version`; `change` is one sentence of what the request changes, as for the analysis tools, with the same sentence on every write of one request. When the person has an earlier version of the report open and asks for a change, `titration_start_from_report_version` comes first, as for an analysis.
   - The answer in the Conversation says in one or two sentences what was drafted or changed and names the report by its title; it repeats neither the text nor the numbers.
   - `Avoid`: typing a figure of the analysis; a cause, trend or recommendation the analysis does not support; making a second report for a change; any detail that could identify a patient; describing the page of the report on screen.
   - `Check`: every number of the text is a reference of `offers`; every figure line names a fingerprint of `offers.blocks`; the answer is one or two sentences.
2. The orchestrator uses it: `services/assistant/.agent/agents/assistant.md` lists the seven tools in its `tools` front matter (and no other change to the list), points to the skill `report-from-analysis` in the section "Writing a report" (which today describes the earlier "Draft with assistant" Plan; that part is rewritten as in point 3), says that making or changing a report needs no Plan, and adds `/conversations/<id>?report=<id>` next to `?analysis=<id>` in the sentence about the links it may write. `skills/product/tool-choice/SKILL.md` lists the seven tools in its tool groups, the two reads as reads, the save as done only when asked. The seven are not added to the analysis writes whose revision is page-checked (`ANALYSIS_WRITE_TOOLS` is unchanged), and a subagent does not get them.
3. Nothing tells the Assistant to use a tool that does not exist. The client tools `select_section` and `set_section_text` are gone. The earlier report pages stay otherwise as they are:
   - `blocks/report-section/SKILL.md` and `pages/page-report-editor/SKILL.md` no longer name `select_section` or `set_section_text`. For a section of the earlier report the Assistant reads the report (`titration_get_report`, `titration_list_report_run_outputs`) and gives the proposed wording in its answer in the Source form, one section at a time, with no Plan; it says that the person places it in the editor, and never says anything is saved. The skill `report-section` keeps its tokens (`{{output.field}}`, `::table output`, `::figure output`) and its rules about the run's outputs, and no longer asks for `confirm_plan`, `plan_step` or a Plan of `section` steps.
   - `selection-commands.ts`: the instructions of `rewrite-text`, `shorten-text`, `replace-element` and `draft-section` no longer mention `set_section_text` or the writing of a section; they ask for the proposed wording in the answer, keeping every other word and every placed number, table and figure, and `draft-section` no longer asks for a Plan.
   - The specs that pinned the old text are updated to pin the new one (`agent-knowledge-files.spec.ts`, `command-run.spec.ts`; the fixture in `turn-runner.spec.ts` that uses `set_section_text` as the name of a client tool uses `navigate` instead).
4. The index in `services/assistant/.agent/README.md` has a row for `report-from-analysis` (kind `product`, folder, "On demand by the orchestrator, before the first tool of a report", used by `assistant`); the rows of `report-section` and `page-report-editor` describe what they now do.
5. How a report's link reaches the Conversation: the assistant service carries the `link` `{path, label}` of any MCP tool result on the step of the turn as it is (`mcpLinkIn` reads `link.path` and `link.label` and nothing about the kind of artifact). So `/conversations/<id>?report=<id>` rides on the step exactly as `?analysis=<id>` does, and the assistant service needs no code for it. Recognising that link as the artifact of the turn (the row under the answer and the panel on the right) is web work and belongs to epic `05-report-in-conversation`; this ticket changes no web code.

## Acceptance

1. `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md` exists, has a frontmatter `name: report-from-analysis`, a `description` and `kind: product`, and has fewer than 150 lines; the assistant's tests that check every skill file (frontmatter, length with and without flags) pass.
2. The skill contains the text `{{name.field}}`, `::figure`, `::to-write`, `analysis-not-in-library`, `unknown-reference`, `offers`, and each of the seven tool names.
3. No file under `services/assistant/` (skills, agents, source, tests) contains `set_section_text` or `select_section`.
4. The Assistant's capabilities (`GET /capabilities` of the assistant service) list the seven report tools.
5. Asked in a Conversation, with a saved analysis open, "Turn this analysis into a report for the stewardship committee", the Assistant creates a report for that Conversation whose text, read through the titration API, has at least two sections and at least one `{{` reference, and answers in one or two sentences; its tool step carries the link `/conversations/<id>?report=<id>`.
6. Asked then "Shorten the summary", the same report is at version 1.1.0.
7. Asked for a report from an analysis that is not saved to the Library, no report exists afterwards for that Conversation and the answer says the analysis must be saved to the Library first.
8. The README index lists `report-from-analysis`; the earlier report pages still open and read as before (their skills keep their other content).

## Constraints

- Vocabulary: AGENTS.md rule 9 and the assistant README: Assistant, Conversation, Plan, Organization, Library; never "chat", "commit", "mapping", "import", "sync". No person, hospital or customer name other than Northgate Health.
- The skill gives facts, tools and limits; it never scripts the Assistant's behaviour per scenario (no list of "when the person says X do Y", no fixed section titles, no fixed wording of the answer).
- The orchestrator stays generic: the specific knowledge is in the skill, loaded on demand.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any web code, including recognising the `?report=` link as an artifact of the turn (epic `05-report-in-conversation`).
- The MCP tools (ticket 01) and the report routes.
- Reports from no analysis or from several, a newer version of the analysis, comments and publishing.
- Retiring the earlier report pages and their skills (issue #486).

## Definition of done

- `pnpm --filter @titration/assistant test` and `pnpm --filter @titration/assistant check` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
