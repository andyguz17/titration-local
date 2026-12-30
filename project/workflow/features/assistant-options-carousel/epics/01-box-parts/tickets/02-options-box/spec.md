# Ticket 02 · The box of options

Feature: `assistant-options-carousel` · Epic: `01-box-parts` · Size: M · Depends on: `01-box-parts/01-option-large-small-row`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20, 21)
- `docs/modules/02-analysis/assistant-options-carousel/brief.md` (the decided behaviour; every text the product draws is under Behaviour)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-carousel/brief.md` (decisions table)
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `docs/decisions/0012-helios-ui-component-library.md`
- `docs/modules/01-conversation/assistant-question-box/brief.md` (the head and the frame of the box)
- `packages/ui/src/components/question-box/question-box.tsx`, `question-box-parts.tsx`, `needs-answer-tag.tsx`
- `packages/ui/src/components/options/` as ticket 01 left it; `options-offer.tsx` for the swipe and the reduced-motion slide that exist today
- Boards in `docs/design/mockups/conversation-first/project/`: `Options.dc.html` (A20), `Options-Motion.dc.html` (A40), `Options-Full.dc.html` (A41), `Options-Ticked.dc.html` (A42), `Options-More-Drawing.dc.html` (A43), `Options-More.dc.html` (A21), `Options-Not-Possible.dc.html` (A33), `Options-Filters.dc.html` (A22); their rules start with `.px-oc` and `.px-optfull` in `conversation-first.css`; pictures in `docs/modules/02-analysis/assistant-options-carousel/reference/`

## Requirement

A new part of `@helios/ui`, the box of options, drawn as boards A20, A40, A42, A21, A33 and A22 draw it. It draws and reports; it keeps nothing the caller needs: the ticks, the option in view and whether the full size is open are given to it and it reports each change.

- **Frame and head.** The frame and the head of the Assistant's question box, shared with `QuestionBox` and not copied: `question-box` exposes what is needed for a box whose content is not rows of answers. Title "Options for the analysis", the tag "Needs your answer", and at the right end "3 of 4" (the option in view of all) or, when the options are rows, "3 options". Under the head the question, and under it an optional line of why; both are the caller's words.
- **With drawings.** The option in view large, as wide as the box; no part of another option shows at the sides. Every option has the same height. Under it the small drawings in the order given, four in a row, further rows of four filled from the left. An arrow at each end of the small drawings, named "Previous option" and "Next option"; on the first option Previous is disabled, on the last Next.
- **Moving.** A small drawing, an arrow, sliding the large option sideways, and the left and right keys while the focus is inside the box put another option in view. The large option slides; with reduced motion it changes with no slide. Only the option in view can be reached with the keyboard or read by a screen reader.
- **Ticking.** Nothing of its own is ticked. The whole large option ticks; a ticked option has the tick on its small drawing.
- **Foot.** At the right: "Cancel", "Add all N" and the primary button. N is the number of options that can be added (never one that is not possible). The primary reads "Add the chosen" and is disabled with none ticked, then "Add the 1 chosen", "Add the 2 chosen". "Add all N" reports every option that can be added; the primary reports the ticked ones; both in the order shown.
- **The eye.** Given a handler, the option in view shows its eye, pressed when the caller says the full size is open.
- **Not possible.** Options that are not possible are shown after every option that can be added, whatever their place in what the caller gave.
- **Rows.** When no option has a drawing the box shows the rows of ticket 01 and no large option, small drawings, arrows or eye. When some have a drawing and some do not, all are large options.
- **Sending.** Told an answer is being sent, the tick boxes, the eye, the arrows, the small drawings and the buttons are off.

Stories: four options none ticked; the third in view with two ticked and the eye pressed; eight options, the fifth in view, two ticked, the last not possible; the not possible one in view; rows with one not possible; sending.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With four options the head reads "1 of 4", four small drawings show, Previous is disabled and Next is not; after Next the head reads "2 of 4" and the second small drawing has `aria-current="true"`.
2. Pressing the fourth small drawing reports the fourth option in view; on the last option Next is disabled.
3. The right key with the focus inside the box reports the next option; the left key the one before; neither goes past the ends.
4. With none ticked the primary button reads "Add the chosen" and is disabled; with two ticked it reads "Add the 2 chosen" and pressing it reports those two ids in the order shown.
5. With eight options of which one is not possible the middle button reads "Add all 7", pressing it reports seven ids, and the option that is not possible is the eighth.
6. With options that have no drawing the box shows rows, the head reads "3 options", and there is no button named "Next option" or "See it full size".
7. Told it is sending, every tick box, small drawing, arrow and button of the box is disabled.
8. The stories listed in the requirement exist.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"). Every text the person reads is the one the feature brief gives, word for word.
- The boards are followed strictly for layout, controls, states and the texts the product draws; the drawings, the names of the options and the Assistant's sentences on them are examples (rule 21). Never style, force or test the inside of a drawing.
- No test of looks: no assertion on colours, borders, shadows or class names.
- No mocked data, no examples and no magic strings in product code; reuse what exists.
- No timer or threshold to hide a loader.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- No new dependency for the slide or the swipe.
- Fidelity checks and the component table of `packages/ui/README.md` follow ADR 0012 and the `ui` skill.

## Out of scope

- `apps/web`: where the box is shown, where the ticks are kept, what an answer does.
- Removing `OptionsOffer`, `OptionsDots` and `ChosenLine` (epic 02, ticket 03).
- The block of the option at full size in the analysis (epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
