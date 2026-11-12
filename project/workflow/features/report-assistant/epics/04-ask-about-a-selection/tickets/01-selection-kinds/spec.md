# Ticket 01 · The Report selection kinds

Feature: `report-assistant` · Epic: `04-ask-about-a-selection` · Size: M · Depends on: `02-assistant-knows-the-report/02-report-pages-and-context`

## Read first

- `docs/modules/03-report/report-assistant/brief.md` (the feature brief; its decisions bind this ticket)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 15)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/03-report/brief.md` (v4): "Walkthrough and why" point 4a, "Agent interactions"
- `docs/design/mockups/report/Select-Phrase.dc.html`, `Select-Number.dc.html`
- `docs/decisions/0018-*.md` (selection as context: `{kind, id, label, excerpt}`), pending rows 129 and 130
- `apps/web/src/stores/selection.ts`, `selection.types.ts`, `apps/web/src/shell/SelectionBar.tsx`, `askAboutSelection.ts`
- `apps/web/src/pages/analyses/useTextSelection.ts`, `SelectableChart.tsx`, `AnalysisDocument.tsx`, `BlockDetail.tsx` (how Analysis registers and sets a selection)
- `apps/web/src/pages/reports/SectionWriting.tsx`, `ReportDocument.tsx`, the number strip with "Ask about it", `services/assistant/src/conversation/turn-context.request.ts`
- Tests to mirror: `apps/web/src/pages/analyses/AnalysisTextSelection.test.tsx`, `AnalysisChartSelection.test.tsx`, `apps/web/src/shell/SelectionBar.test.tsx`

## Requirement

A report registers its selection kinds with the Shell selection registry, in the Editor (Visual) and in the Document: `text` for words selected inside one section, `report-number` for a placed number, `report-element` for a placed table or figure. Every selection is anchored on its section: its id is the section's id; its label says what it is ("Selected text", the value and title of the number, the title of the table or figure); its excerpt is the words, or the value with the ref it comes from. The bar offers Ask (⌘I) only; Comment is not offered. "Ask about it" on the strip of a number is enabled and does what Ask does for that number. The Conversation that opens carries the selection as its context, shows it as the chip, and when empty reads "Ask about" the thing with "Answers stay here.". A selection that crosses two sections, or sits in the Sources appendix, shows no bar.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a written section in the Editor, when the person selects words, then the bar shows Ask and no Comment; pressing it opens the Conversation with the chip "Selected text" and the empty text "Ask about the selected text" with "Answers stay here.".
2. Given a placed number, when the person selects it and presses "Ask about it", then the Conversation opens with a chip that shows the number's value.
3. Given a placed table or figure, when the person selects it, then Ask is offered and the chip shows its title.
4. The same three selections work in the Document.
5. The first turn of such a Conversation is stored with `context.selection` whose `kind` is the kind selected and whose `id` is the section's id.
6. Selecting across two sections shows no bar.

## Constraints

- Use the selection registry and bar as they are; add nothing Report-only to the Shell.
- The excerpt reaches the Assistant and the stored turn, never a log.
- One standard with Analysis: reuse what Analysis already has (component, hook, tool shape, wording pattern); when it lives inside `pages/analyses`, move it to a shared place and keep Analysis working, never copy it.
- The Assistant gets nothing a person does not have: no endpoint, check or state that exists only for it.
- Vocabulary: Assistant, Conversation, Plan; never "chat". No protected health information, tool input, tool result or text in any log.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The starters (ticket `02-starters-by-kind`) and the marker (ticket `03-conversations-marker`).
- Comment on a selection (`report-review-and-approval`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
