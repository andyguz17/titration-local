# Ticket 01 · The question box in `@helios/ui`

Feature: `assistant-question-box` · Epic: `01-question-box` · Size: M · Depends on: none

## Read first

- `docs/modules/01-conversation/assistant-question-box/brief.md` (Behaviour, States, Acceptance, the table "What each consumer passes")
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md` (decisions 3, L2)
- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20, 21)
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` (Assistant parts, stories, the tag `inferred`)
- Boards in `docs/design/mockups/conversation-first/project/`: `Studio-Publish-Asks.dc.html` (P9), `Way-Forward.dc.html` (C27), `Way-Forward-Second.dc.html` (C28), `Saved-Which.dc.html` (A25), `Report-Which.dc.html` (R5), `Studio-Topic-Asks.dc.html` (P11); styles `.px-askq`, `.px-opt`, `.px-need` in `conversation-first.css` between the markers "after the demo" (the last pass is the design)
- `packages/ui/src/components/options/option-choice.tsx`, `plan/plan.tsx` (`PlanQuestion`), `orb/orb.tsx`, `turn-summary/turn-summary.tsx`, `packages/ui/src/index.ts`

## Requirement

`@helios/ui` exports one question box that can draw every board above and nothing else is needed to draw them. It is a drawn part: it holds no data fetching and decides no wording.

- Head, one line: the Assistant's orb at 18 px (a new size of the existing orb, not a second orb), the title, the tag "Needs your answer" (the shared part of ticket 02), and at the right end either the progress (one segment per question, "N of M", the arrows "Previous question" and "Next question") or a short label.
- Body: an optional question line, an optional line of why, the answer rows. A row has its words, an optional second line, an optional note at the right ("Assumed", "Suggested"), and can be set apart under a hairline. One row at most is picked.
- The row "Something else…" for an answer of the person's own is the last row and exists only when the box has a foot (decision 3).
- Foot, optional: a sentence, an optional quiet second action, and the primary button, whose words the caller gives ("Next", or the name of the action on the last question).
- With several questions only the one in view is drawn; the arrow that leads nowhere is dimmed and does nothing.
- The primary button is disabled while the question in view has nothing picked and nothing typed (L2).
- In a box with no foot, picking a row reports the answer at once.
- Typing in "Something else…" clears the picked row of that question; picking a row clears the typed text.

## Acceptance

1. Stories exist for P9, C27, C28, A25, P11 and R5 (R5 without its search field), each drawn with this one component.
2. A story with a suggested answer shows that row picked when the question appears, with its note; picking another row moves the mark and leaves the note where it was.
3. With two questions, the head says "1 of 2", then "2 of 2" after the primary button; "Previous question" on the first and "Next question" on the last do nothing.
4. Going back keeps what was picked or typed on each question.
5. The primary button cannot be pressed with nothing picked and nothing typed.
6. A box without a foot has no "Something else…" row and reports the answer when a row is picked.
7. The second action, when given, can be chosen on any question and reports that it was chosen, with no answers.
8. Every row, arrow, the field and the buttons are reachable and usable with the keyboard, in light and dark.

## Constraints

- Tokens only, no hex, no shadow, hairlines only; sentence case; no decorative icon (`.agents/skills/ui/SKILL.md`).
- No search field among the answers: it belongs to `report-asks-which-analysis`.
- The typed state of "Something else…" and more than two questions are not drawn: build them by the same rules and tag their stories `inferred`.
- Looks are not tested (no colour, pixel or class assertions); tests cover behaviour.
- Update the library map in `.agents/skills/ui/SKILL.md` and `packages/ui/README.md` with the new part.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The bubble of answers and the sentence under the composer (ticket 02).
- Any change in `apps/web` or to `PlanQuestion` (ticket 04 decides what leaves).
- The orb in the top bar and the tag in the list of conversations (`assistant-question-waiting-mark`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
