# Ticket 01 · The large option, the small drawing and the row

Feature: `assistant-options-carousel` · Epic: `01-box-parts` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20, 21)
- `docs/modules/02-analysis/assistant-options-carousel/brief.md` (the decided behaviour; every text the product draws is under Behaviour)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-carousel/brief.md` (decisions table)
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `docs/decisions/0012-helios-ui-component-library.md`
- `packages/ui/src/components/options/option-choice.tsx`, `option-drawing.tsx`, `option-drawing.test.tsx`, `options-offer.test.tsx` (the tests of `OptionChoice` live there today)
- `packages/ui/src/components/preview-box/` (the eye of a preview: its icon, its pressed state, its name "See it full size")
- Boards in `docs/design/mockups/conversation-first/project/`: `Options.dc.html` (A20), `Options-Motion.dc.html` (A40), `Options-Full.dc.html` (A41), `Options-Ticked.dc.html` (A42), `Options-More-Drawing.dc.html` (A43), `Options-More.dc.html` (A21), `Options-Not-Possible.dc.html` (A33), `Options-Filters.dc.html` (A22); their rules start with `.px-oc` and `.px-optfull` in `conversation-first.css`; pictures in `docs/modules/02-analysis/assistant-options-carousel/reference/`

## Requirement

Three parts of `@helios/ui`, in `components/options`, each exported from the package and each with stories.

- **The large option** (`OptionChoice`, boards A20, A41, A33). It keeps what it has (tick box, name, the line of what it is best for, the drawing fitted to one height, the whole box ticks, the option that is not possible with its reason). It gains the eye at its top right corner: a button named "See it full size" that reports a press and shows as pressed when told so. With no handler for the eye the option has no eye; an option that is not possible and one with no drawing never have one. Pressing the eye does not tick the option.
- **The small drawing** (new, boards A20, A42, A21, A33). A button whose accessible name is the option's name, that shows the option's drawing small with no text of its own, and reports a press. States it is told: in view (`aria-current`), ticked (a small tick on it), not possible (a crossed circle in place of the drawing), off (cannot be pressed while an answer is being sent). An option with no drawing gives an empty small box.
- **The row** (new, board A22). An option with nothing to draw: a tick box, the name and one line; the whole row ticks. Not possible: faded, tick box disabled, its line is "Not possible: " followed by the reason with its first letter in lower case, and nothing in it reacts to a press.

The tests of `OptionChoice` move to a test file of their own.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The large option given a handler for the eye shows a button named "See it full size"; pressing it reports once and does not change the tick; told it is seen, the button has `aria-pressed="true"`.
2. The large option with no handler for the eye, with no drawing, or not possible has no button named "See it full size".
3. The small drawing is a button named after its option; in view it has `aria-current="true"`; pressing it reports once; off, a press reports nothing.
4. A small drawing of an option that is not possible shows no drawing and is still named after the option.
5. The row ticks and unticks from a press anywhere on it; not possible, its tick box is disabled, a press reports nothing and its line starts with "Not possible: ".
6. Stories exist for: the large option with the eye and with the eye pressed; the small drawing in view, ticked, dimmed and not possible; the row plain, ticked and not possible.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"). Every text the person reads is the one the feature brief gives, word for word.
- The boards are followed strictly for layout, controls, states and the texts the product draws; the drawings, the names of the options and the Assistant's sentences on them are examples (rule 21). Never style, force or test the inside of a drawing.
- No test of looks: no assertion on colours, borders, shadows or class names.
- No mocked data, no examples and no magic strings in product code; reuse what exists.
- No timer or threshold to hide a loader.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Fidelity checks and the component table of `packages/ui/README.md` follow ADR 0012 and the `ui` skill: add what they ask for a new part.

## Out of scope

- The box that puts the parts together (ticket 02).
- `apps/web`.
- Removing `OptionsOffer`, `OptionsDots` and `ChosenLine` (epic 02, ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
