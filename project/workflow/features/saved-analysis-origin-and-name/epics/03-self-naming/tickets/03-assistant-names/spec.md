# Ticket 03 · The Assistant names the analysis

Feature: `saved-analysis-origin-and-name` · Epic: `03-self-naming` · Size: M · Depends on: `03-self-naming/02-sibling-names`

## Read first

- `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md` (the feature brief; Behaviour, States, Acceptance)
- `/home/andres/Helios/titration/.claude/workflow/features/saved-analysis-origin-and-name/brief.md`, "Decisions from the briefing"
- `AGENTS.md` (rules 1, 2, 9, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/mcp/Titration/PageAnalysisTools.cs`, `PageAnalysisVersionTools.cs` and their tests in `services/mcp/Titration.Mcp.Tests/`
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md` (lines 60-125), `.agent/skills/product/tool-choice/SKILL.md`, `.agent/agents/assistant.md` (the tool list)
- `docs/design/modules/12-playbooks/brief.md` line 29 (the name of a playbook, the same idea)

## Requirement

The Assistant can give an analysis its name and learn which names are in use.

- A tool `titration_name_analysis(analysisId, title)` that runs `NameAnalysis` as the Assistant. Its result says the name the analysis now has. When titration answers `title_taken`, the result says that name is in use by another analysis of the playbook and lists the names in use. When it answers `title_set_by_person`, the result says the person named this analysis and gives that name.
- `titration_create_page_analysis` answers a `title_taken` the same way, so the Assistant can make the analysis under another name.
- The tool is in the Assistant's tool list, and the analysis-page skill says, as plain facts and in the present tense: an analysis has one name, which says what the analysis is on its latest version; the name is the Assistant's to keep true as the analysis changes; analyses that started from one playbook each have their own name.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The MCP server lists `titration_name_analysis` with a description, and the Assistant's tool list holds it.
2. Called for an analysis, the tool's result carries the new name, and titration reads it back with `titleSetBy` `assistant`.
3. Called with a name a saved sibling has, the result names the names in use and the analysis keeps its name; called for an analysis a person named, the result gives the person's name.
4. In a Conversation, after the Assistant changes an analysis at the person's request, the analysis has a name the Assistant gave that differs from the playbook's question when the change set it apart.

## Constraints

- The skill and the tool descriptions state what is, never what the Assistant must not do or what used to be; they give tools, data and context and leave the judgement of when and how to name to the Assistant. No scripted phrases, no examples lifted from the boards as a form to follow.
- The tool result is text for the Assistant; it carries names of the same Organization only.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, Library, playbook.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change to how the Assistant answers the person about names.
- The Conversation's row and the web (`04-current-name-everywhere`).

## Definition of done

- Tests for the new tool pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `test`, and the Assistant's `check` and `test`, are green.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
