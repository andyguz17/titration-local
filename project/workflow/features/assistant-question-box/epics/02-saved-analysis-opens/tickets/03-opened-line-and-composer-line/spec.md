# Ticket 03 · The line that says which analysis was opened, and the line under the composer

Feature: `assistant-question-box` · Epic: `02-saved-analysis-opens` · Size: M · Depends on: `02-saved-analysis-opens/02-open-saved-in-this-conversation`

## Read first

- `docs/modules/02-analysis/assistant-opens-saved/brief.md`, sections "The turn (A24)", "States", "Acceptance"; `reference/Saved-Opened.png`
- `docs/design/mockups/conversation-first/project/Saved-Opened.dc.html` (A24)
- `docs/modules/01-conversation/conversation-turn-summary/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md`, points L5, L11; pending row 365 of `docs/design/05-pending.md`
- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20, 21); `.agents/skills/ui/SKILL.md`
- `apps/web/src/shell/savedVersionLines.ts` (`ThreadLine`, 14-19, 70-114), `apps/web/src/shell/TurnChangedList.tsx` 94-122, `apps/web/src/shell/AssistantConversation.tsx` 162-213
- `packages/ui/src/components/turn-summary/turn-summary.tsx` (`ChangedLine`, `ChangedName`, `ChangedLink`)
- `apps/web/src/pages/conversation/ConversationComposer.tsx` 59-92 (`noteOf`), `apps/web/src/pages/conversation/knownName.ts`
- The result of `open_saved_analysis` (ticket 02): `opened { analysisId, name, version, owner, mine }`, kept on the turn's step

## Requirement

A turn in which the Assistant opened a saved analysis says so in its list of what changed, at the end of the turn, and the composer says the person is working on their saved analysis and which version a change becomes.

## Acceptance

1. The turn's list of what changed has one line with a check: "Opened <name>, your saved analysis, on version N · Open a different one". The name is bold (`ChangedName`), "Open a different one" is a `ChangedLink` at the end, and the whole reads on one line at the width of board A24.
2. When someone else saved the analysis, the line reads "Opened <name>, saved by <person>, on version N · Open a different one".
3. The line sits in the list at the end of the turn, after the answer and its suggestions; it is not a line between paragraphs and not a banner. A turn has one list.
4. The name in the line is the name in the header on the right; if the analysis is renamed later, the line shows the current name.
5. After a reload the turn shows the same line.
6. "Open a different one" is a link the person can reach by keyboard. What it brings is ticket `03-asks-which-saved/02-open-a-different-one`; this ticket gives the line one place to pass that action in.
7. While an analysis saved in the Library is open on its latest version in a conversation, the line under the composer reads "You are working on your saved analysis. A change you ask for becomes version N+1.", N being its latest version. It replaces "Every change you ask for becomes a new version." for that case only.
8. The other notes keep their order of priority: options waiting, a report open, an earlier version open and previews waiting still win over it.
9. The placeholder stays "Ask, or say what to change on the right".

## Constraints

- Copy exactly as written above; the line and the note are drawn by the product, never by the Assistant.
- Use the `@helios/ui` turn-summary parts; no parallel component and no custom CSS in `apps/web`.
- The line is derived from what the turn recorded (the client tool's step), not from the Assistant's prose.
- Tests check structure and product text, never looks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The question "Open a different one" brings: epic 03.
- A row "Analysis · open on the right" under the answer: A24 draws none.
- The header and the subtitle of the saved analysis: built (`saved-analysis-origin-and-name`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
