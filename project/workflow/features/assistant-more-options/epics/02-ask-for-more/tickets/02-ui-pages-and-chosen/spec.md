# Ticket 02 · The block: pages, dots and what is chosen

Feature: `assistant-more-options` · Epic: `02-ask-for-more` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/assistant-more-options/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` (decisions table)
- `packages/ui/src/components/options/options-offer.tsx`, `option-choice.tsx`, `options-offer.stories.tsx`, `options-offer.test.tsx`
- `packages/ui/README.md`
- `docs/design/mockups/conversation-first/project/Options-More.dc.html`, `Options-More-First.dc.html`, `Options.dc.html` and the rules `.px-*` of block 6 in `conversation-first.css`

## Requirement

The block of options of `@helios/ui` shows a choice made of one or more sets, one set per page, as boards A21 and its first-page board draw.

- One set: the block is exactly what ships today (heading, options, foot with Cancel, "Add all", "Add the N chosen"), plus the field and "More options" now enabled.
- Two or more sets: above the heading the line "Options 2 of 3 · you asked “the sentence”" ("· the first ones" on the first page); under the options the page dots, one per set, the current one long and in the accent colour; pressing a dot or sliding the options sideways changes the page; the long dot moves with a short transition that respects reduced motion. When a set arrives the block shows it.
- Ticks belong to the choice, not to the page: they stay when the page changes.
- With two or more sets, a line above the buttons reads "N chosen" followed by the name of each chosen option with a small cross that unticks it; with none chosen it reads "Nothing chosen yet".
- The primary button counts across pages: "Add the N chosen"; with none it is disabled and reads "Add the chosen", as today.
- The middle button: one set, "Add all"; more sets, "Add these N" where N is the options in view that can be ticked, followed by " + M chosen" when M options are chosen on other pages. Pressing it chooses those N and the M.
- The field under the foot: placeholder "None of these? Say what to try: other kinds of chart, other colours, another grouping"; "More options" with the Assistant's star, standard button, disabled while the field holds no text other than spaces; pressing it (or Enter in the field) reports the sentence and the ticked ids; the field keeps the sentence.
- Dots and buttons are real buttons with names a screen reader says ("Options 1 of 2", "Remove Heat map by week from the chosen").

## Acceptance

Observable statements; the validator checks them from the outside.

1. With one set the block shows no dots, no line above the heading and no chosen line, and the middle button reads "Add all".
2. With two sets and the second in view the line above the heading reads "Options 2 of 2 · you asked “<sentence>”" and two dots show, the second marked current.
3. A tick made on page 1 is still there after going to page 2 and back.
4. With 2 chosen on page 1 and 3 options that can be ticked on page 2, the middle button on page 2 reads "Add these 3 + 2 chosen" and pressing it reports 5 ids; with 1 of the 3 also ticked it still reads "Add these 3 + 2 chosen" and the primary reads "Add the 3 chosen".
5. The chosen line names every chosen option of every page; pressing a cross unticks that option and the counts follow.
6. "More options" is disabled with an empty field and with spaces only; with text, pressing it reports the trimmed sentence and the ticked ids once.
7. Stories exist for: two sets on the second page, two sets on the first page, three sets.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- Boards are followed strictly (rule 10): spacing, colours and sizes from the tokens the boards use; no arrows, no labelled pager.
- No new dependency for the sliding of pages.
- The option that is not possible and the loader are other tickets; leave the places where they plug in obvious but do not draw them.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `apps/web`.
- The loader while a set is drawn (ticket 04) and the option that is not possible (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
