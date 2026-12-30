# Ticket 02 · The Add button offers two ways to start

Feature: `playbook-versions-and-fixes` · Epic: `04-studio-clarity` · Size: S · Depends on: `01-design/01-fold-boards`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (decision 14; "Add button" under What was found)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20) and `.agents/skills/ui/SKILL.md`
- The board: `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/proposal/project/Add-Pressed.dc.html` and its folded board in `docs/design/mockups/conversation-first/project/` (ticket `01-design/01-fold-boards` names it); the copy is in `proposal/build.py` of the same feature folder (section G)
- The button today: `apps/web/src/pages/conversation/PlaybookPieces.tsx` (`PieceBar`, `focusComposer`), `apps/web/src/pages/conversation/composerFocus.ts`, `packages/ui/src/components/piece-strip/piece-strip.tsx` (`PieceStripAdd` only calls its `onClick`)
- Suggestions today (`.cv-next`, the group `You could ask next`): `packages/ui/src/components/suggestions/suggestions.tsx`, `apps/web/src/pages/conversation/ConversationSuggestions.tsx` (picking one sends it), its place in `apps/web/src/pages/conversation/ConversationPage.tsx`
- The composer: `apps/web/src/pages/conversation/ConversationComposer.tsx` (its text, `inStudio`), `apps/web/src/pages/conversation/composer-placeholder.ts`
- The paragraph "The pieces of a playbook" of `apps/web/README.md` (it says Add "only puts the focus")

## Requirement

Pressing `Add an analysis or a report` in the strip of the studio takes the person to the composer and offers ways to start, without asking the Assistant anything.

1. The focus goes to the composer of the Conversation, as today.
2. While the offer is shown and the Assistant is idle, the composer's placeholder reads `Describe the analysis or the report to add`.
3. At the end of the conversation, where the Assistant's suggestions show, the web shows the line `What should I add? Say it in your own words, or start from one of these.` and under it the group `You could ask next`, drawn as every suggestion is, with:
   - `Add an analysis` (derived copy: the board draws a sample sentence the product cannot know);
   - `Add a report people can make from <analysis name>`, only when the draft holds an analysis. The analysis is the piece shown when that is an analysis, otherwise the first analysis of the draft.
4. Choosing a suggestion writes its text in the composer, replacing what was there, keeps the focus there with the cursor at the end, and sends nothing. The analysis one writes `Add an analysis of ` (the person finishes the sentence); the report one writes its own text.
5. While the offer is shown the Add button is drawn pressed (`aria-pressed="true"`, as the board) and the Assistant's own suggestions of the last turn are not shown, so there is one group `You could ask next`. Pressing Add again changes nothing.
6. The offer ends when the person sends a message; the placeholder and the Assistant's suggestions are then as before. It is not stored: after a reload it is not there.

## Acceptance

Observable statements; the validator checks them from the outside.

1. In a draft with no analysis, pressing Add puts the focus in the composer, shows the placeholder of point 2, the line of point 3 and a group `You could ask next` with exactly one button, `Add an analysis`.
2. In a draft with an analysis named X, the group has exactly two buttons: `Add an analysis` and `Add a report people can make from X`; the Add button has `aria-pressed="true"`.
3. Pressing the report suggestion leaves `Add a report people can make from X` as the composer's text with the focus in it; no message appears in the conversation, no turn starts and the draft's pieces do not change.
4. Pressing `Add an analysis` leaves `Add an analysis of ` as the composer's text.
5. After a reload the line and the group are gone and the placeholder reads `Say what the playbook should show or let people choose`.

## Constraints

- Nothing is sent to the Assistant or to Titration by pressing Add or by choosing a suggestion; the texts are the web's.
- Reuse `Suggestions` of `@helios/ui` as it is; a missing prop (the pressed look of `PieceStripAdd`) is added in `packages/ui` with its story, never restyled in the web.
- Pieces are still added by asking: no form, no menu, no modal.
- Vocabulary of rule 9; the line and the placeholder are the board's, letter for letter.
- Rule 20: no test for copy alone; the tests that describe "Add only focuses the composer" change with it.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change to what the Assistant suggests after a turn, or to its prompt or tools.
- Suggestions for a new playbook before Add is pressed.
- A different behaviour for a published playbook (epic `05-playbook-versions`): the button behaves the same wherever the strip shows.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; `apps/web/README.md` says what Add does now.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
