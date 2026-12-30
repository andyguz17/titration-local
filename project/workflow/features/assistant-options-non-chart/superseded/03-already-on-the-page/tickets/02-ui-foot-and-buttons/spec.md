# Ticket 02 · The block for a choice with something on the page

Feature: `assistant-options-non-chart` · Epic: `03-already-on-the-page` · Size: M · Depends on: `02-option-without-drawing/03-ui-neutral-field`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- `docs/modules/02-analysis/assistant-options-non-chart/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` (decisions 1, 2, 4 to 11)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/proposal/F1-Filters-In-Place.png`, `F2-Filters-Unticked.png` (the approved boards; after epic 01 they are `docs/design/mockups/conversation-first/project/Options-Filters.dc.html` and `Options-Filters-Unticked.dc.html`)
- `packages/ui/src/components/options/options-offer.tsx`, `option-choice.tsx`, `options-pages.tsx`, stories and tests

## Requirement

An option of the block of `@helios/ui` can say it is on the page. When at least one option of the whole choice (every page) says so, the block takes this form; otherwise it is as today.

- Label: "The Assistant is waiting for your choice · the page is unchanged until you choose".
- Under each name the line starts with "On the page today · " for an option on the page and with "New · " for any other that is possible, followed by the line the option carries. An option that is not possible is as today.
- Foot line: "N on the page today, M new chosen." where N counts the ticked options that are on the page and M the other ticked ones, over every page; with M of 0, "N on the page today, nothing new chosen." When options on the page are unticked, a second sentence in stronger text names them in the order they were offered: "Hospital leaves the page.", "Hospital and Service leave the page.", "Period, Hospital and Service leave the page."
- Buttons: "Cancel" and one primary, "Use the N chosen", N being every tick of the choice. No middle button. The primary is disabled while nothing is ticked and while the ticks are exactly the options on the page.
- The primary reports every ticked id of the choice; Cancel, the field, "More options", the pages, the dots and the chosen line behave as today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A choice with three options on the page and two new ones, starting with the three ticked, shows the label of this form, "3 on the page today, nothing new chosen." and a disabled "Use the 3 chosen"; there is no "Add all".
2. Ticking one new option gives "3 on the page today, 1 new chosen." and an enabled "Use the 4 chosen".
3. Unticking one on the page then gives "2 on the page today, 1 new chosen. Hospital leaves the page." and "Use the 3 chosen"; unticking a second names both with "and" and "leave".
4. With nothing ticked the primary is disabled.
5. Lines start with "On the page today · " or "New · " as the option says; in a choice with no option on the page no line gets a prefix and the label and buttons are today's.
6. The primary reports the ticked ids of every page.
7. Stories show the arrival, one new ticked, and one on the page unticked.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The product never knows what is being chosen: no code, test name, type or text says "filter" or "control". Filters are only the example the board draws.
- No mocked data, no example values and no compared or sent magic strings in product code (a typed field decides, never a word inside a text).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Colours, spacing and the stronger text of what leaves follow the board's rules; no hex colours or magic sizes where a token exists.

## Out of scope

- Deciding which options are ticked on arrival: the block starts from the ticks it is given (ticket 03).
- A mark for what is new on the page (pending row 330).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
