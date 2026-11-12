# Ticket 03 · The conversations marker on sections

Feature: `report-assistant` · Epic: `04-ask-about-a-selection` · Size: M · Depends on: `04-ask-about-a-selection/01-selection-kinds`

## Read first

- `docs/modules/03-report/report-assistant/brief.md` (the feature brief; its decisions bind this ticket)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 15)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/03-report/brief.md` (v4): "Walkthrough and why" points 4a, 5 and 7
- `docs/design/mockups/report/Select-Phrase.dc.html` (rows), `Document.dc.html` (titles)
- pending row 128 (pressing the marker opens All conversations grouped)
- `apps/web/src/pages/analyses/useBlockConversationCounts.ts`, `BlockConversationMarker.tsx`, `BlockList.tsx`, `AnalysisDocument.tsx`, `apps/web/src/stores/assistant.question.ts` (`conversationsAboutBlock`)
- `packages/ui/src/components/selection-ask/selection-ask.tsx` (`ConversationMarker`), `packages/ui/src/components/item/list-row.tsx`, `document-view/document-view.tsx`
- `apps/web/src/pages/reports/SectionList.tsx`, `ReportDocument.tsx`
- Test to keep green: `apps/web/src/pages/analyses/AnalysisConversationMarker.test.tsx`

## Requirement

Sections show how many Conversations are about them. The count of a section is the number of the person's Conversations whose selection is anchored on that section; the marker ✦ N sits on the section's row in the Sections list and next to its title in the Document, and is absent when the count is zero. Pressing it opens All conversations grouped as it does for a block. The counting and the marker are the ones Analysis uses for blocks, moved to a place both modules share; Analysis shows what it showed.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given one Conversation started from a selection in a section, then that section's row shows the marker with 1 and no other row shows a marker.
2. Given the same, the Document shows the marker with 1 next to that section's title.
3. Given a second Conversation on the same section, the marker shows 2.
4. Pressing the marker opens the list of Conversations with a group for that section.
5. The marker is still there after the page is reloaded.
6. The Analysis block markers behave as before.

## Constraints

- One counting hook and one marker for blocks and sections; nothing duplicated in `pages/reports`.
- The marker has an accessible name that says how many conversations and about what.
- One standard with Analysis: reuse what Analysis already has (component, hook, tool shape, wording pattern); when it lives inside `pages/analyses`, move it to a shared place and keep Analysis working, never copy it.
- The Assistant gets nothing a person does not have: no endpoint, check or state that exists only for it.
- Vocabulary: Assistant, Conversation, Plan; never "chat". No protected health information, tool input, tool result or text in any log.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Comment counts (`report-review-and-approval`).
- A marker on the library rows.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
