# Ticket 04 · The studio with tabs

Feature: `playbook-studio-tabs` · Epic: `02-tabs` · Size: M · Depends on: `02-tabs/01-folder-tabs`, `02-tabs/03-three-views`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `.agents/skills/ui/SKILL.md`
- Boards P5, P6, `Studio-More-Open`, `Studio-More-Picked`; P21 and P23 only for what they say, not their layout
- `apps/web/src/pages/conversation/PlaybookPanel.tsx`, `PlaybookPieces.tsx`, `PlaybookStoredVersion.tsx`, `ShownPageFrame.tsx`, `addOffer.ts`, `ConversationSuggestions.tsx`; `packages/ui/src/components/split/split.tsx`
- Tests: `apps/web/src/shell/ConversationStudioPieces.test.tsx`, `ConversationStudio.test.tsx`, `PlaybookStudioVersions.test.tsx`

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

The view Analyses is the folder tabs of ticket 01 over the open analysis, in the order of the playbook.

- Picking a tab, or one under "N more", opens that analysis; the address keeps which one, so a reload shows it. Header and version line do not change.
- A new analysis opens as soon as it is in the playbook, also when it is the fifth or later. When the open one is removed its neighbour opens. A renamed analysis renames its tab.
- The + tab, "Ask for another analysis", puts the cursor in the composer with the placeholder "Describe the analysis to add". It sends nothing. The line "What should I add?" and its suggestion stay as built.
- The panel is fixed: header, version line and tabs stay; the analysis fills the panel edge to edge and scrolls inside; the page never scrolls.
- No analysis yet: the introduction shown today, with only the + tab above it.
- An analysis that no longer runs: a warning icon on its tab with the tooltip "This analysis no longer runs", and the notice shown today inside the panel.
- An earlier published version shows its own analyses as tabs, read-only, without +.
- The strip of pieces and the line of a piece leave `apps/web` and `packages/ui` with their stories and tests.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Three analyses: three tabs in order, then +. Seven: four tabs, "3 more", +, on one line.
2. Picking "3 more" then an analysis makes it the fourth tab, open, and survives a reload.
3. Scrolling a long analysis leaves the tabs where they are and the page unscrolled.
4. A new analysis opens by itself.
5. No strip, no "Add an analysis" button, no version of an analysis in the studio.

## Constraints

- The choices of an analysis are drawn by its own page (pending row 259): add no row.
- No stand-in for the loader of `loader-always-centred`: keep today's wait, centred only if it already is.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- The Assistant opening a tab on its own judgement (`playbook-studio-topic-tabs`).
- Dragging or reordering tabs.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @helios/ui check`, `test`, `build` and `pnpm --filter @titration/web check`, `test` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
