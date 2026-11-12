# Ticket 02 · The starters of each kind

Feature: `report-assistant` · Epic: `04-ask-about-a-selection` · Size: S · Depends on: `04-ask-about-a-selection/01-selection-kinds`, `03-assistant-writes-under-a-plan/02-report-page-tools`

## Read first

- `docs/modules/03-report/report-assistant/brief.md` (the feature brief; its decisions bind this ticket)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 15)
- `.agents/skills/backend/SKILL.md`
- `docs/design/modules/03-report/brief.md` (v4): "Walkthrough and why" point 4a
- pending rows 129, 130 and 131; `.claude/workflow/features/assistant-selection-ask/brief.md` decisions 2 and 3 are restated here: starters per kind live in the service catalog, their labels are short
- `services/assistant/README.md` (the catalog and its `selection` parameter), the migration `0013_selection_starters.sql`, `services/assistant/src/conversation/commands/selection-commands.ts`, `commands/explain.ts`, `get-catalog/`
- `services/assistant/.agent/skills/pages/page-report-editor/SKILL.md` (written by epic 02)
- Tests: `services/assistant/src/conversation/catalog-command.spec.ts`

## Requirement

The catalog offers the starters of the Report selection kinds on the pages `report-editor` and `report-document`, seeded the way the Analysis ones are. `text`: Explain, Rewrite, Make it shorter (the commands Analysis has for a passage, now also on the Report pages). `report-number`: Explain, Where it comes from. `report-element`: Explain, Change it in the analysis, Replace. What each does: Explain on a number answers in at most two short sentences what the number is, in plain words, then its sources, never a paragraph; Where it comes from names the analysis, version, run, output and data as of; Explain on a passage or an element stays short; Change it in the analysis opens the analysis the report reads; Rewrite, Make it shorter and Replace are changes: the Assistant says in one sentence what it will do, asks once, then writes the section with the page tool changing only the selected passage or element and keeping every placed number, table and figure it does not replace. Policies follow the catalog: the explaining ones answer, the changing ones propose.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET /catalog?page=report-editor&selection=text` lists the starters Explain, Rewrite and Make it shorter; with `selection=report-number` it lists Explain and Where it comes from; with `selection=report-element` it lists Explain, Change it in the analysis and Replace; `page=report-document` answers the same.
2. The starters of the Analysis pages are unchanged.
3. Given a sentence selected in a written section, when the person picks Make it shorter and confirms once, then only that sentence is shorter, the rest of the section is as it was, and the section reads "Unsaved changes".
4. Given a number selected, when the person picks Explain, then the answer is at most two sentences and a sources line follows it.

## Constraints

- A migration adds the rows; the instruction text of each command sits where the other selection commands keep theirs. No starter for Comment or Compare with the newer run.
- One standard with Analysis: reuse what Analysis already has (component, hook, tool shape, wording pattern); when it lives inside `pages/analyses`, move it to a shared place and keep Analysis working, never copy it.
- The Assistant gets nothing a person does not have: no endpoint, check or state that exists only for it.
- Vocabulary: Assistant, Conversation, Plan; never "chat". No protected health information, tool input, tool result or text in any log.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New selection kinds on other modules.
- Changing the labels Analysis shows.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
