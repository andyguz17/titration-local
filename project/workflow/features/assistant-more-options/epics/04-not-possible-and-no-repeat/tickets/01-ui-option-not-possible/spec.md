# Ticket 01 · The option that is not possible

Feature: `assistant-more-options` · Epic: `04-not-possible-and-no-repeat` · Size: S · Depends on: `02-ask-for-more/02-ui-pages-and-chosen`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/assistant-more-options/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` (decisions table)
- `packages/ui/src/components/options/option-choice.tsx`, `options-offer.tsx`, stories and tests
- `docs/design/mockups/conversation-first/project/Options-More.dc.html` (the fourth option) and the rules `.px-card--off`, `.px-card__why` in `conversation-first.css`

## Requirement

The option of `@helios/ui` has a form for what is not possible, as A21 draws it: the box faded, a disabled tick box, the name, the small line "Not possible with your data", and in the place of the drawing the reason in one or two sentences. No chart, no placeholder chart, no number. The whole box does not react to a press.

In the block: such an option is never ticked, never in the chosen line, never counted by "Add these N" or "Add all", never reported by either add button. A page whose options are all not possible has the middle button disabled.

## Acceptance

Observable statements; the validator checks them from the outside.

1. An option with a reason shows "Not possible with your data" and the reason, a disabled tick box, and no drawing.
2. Pressing it changes nothing: the counts and the chosen line stay.
3. On a page with 3 options that can be ticked and 1 not possible, the middle button counts 3 and reports 3 ids.
4. On a page where every option is not possible the middle button is disabled.
5. A screen reader reads the name, "Not possible with your data" and the reason.
6. A story shows a page with one option that is not possible and a page where all are.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The colours and the fade are those of the board's rules; the reason is text, "Data" inside it is not a link.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deciding what is not possible (ticket 02).
- A link or a task from the reason (pending row 328).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
