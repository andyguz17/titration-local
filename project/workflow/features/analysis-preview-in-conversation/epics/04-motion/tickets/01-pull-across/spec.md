# Ticket 01 · The preview is pulled across

Feature: `analysis-preview-in-conversation` · Epic: `04-motion` · Size: M · Depends on: `03-add-and-take-out/02-after-add-in-the-conversation`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/analysis-add-from-preview/brief.md`, "Behaviour" steps 1 to 6 and "Acceptance"; `docs/design/mockups/conversation-first/project/Preview-Pulled.dc.html`; the keyframes `px-press`, `px-pv`, `px-slot`, `px-slotin`, `px-pull` of `docs/design/mockups/conversation-first/project/conversation-first.css`
- What ticket `03-add-and-take-out/02-after-add-in-the-conversation` built; `apps/web/README.md` (the frame and its messages)

## Requirement

The add of a preview plays the motion of A15 once, with the order and the times of the brief: the button gives; the page scrolls and a space opens at its end with a dashed accent outline; a copy of the part lifts exactly from the body of the preview, travels above everything and grows to the real size of the part while the preview fades; it settles with one small overshoot; it becomes the real part with its mark.

- It starts when the new version is ready: the wait before it is the busy button, with no timer.
- It starts at the real size and place of the preview and ends at those of the part.
- The copy takes no clicks and is hidden from assistive technology. The page stays usable.
- The tag and the list appear when it ends.
- It does not play with reduced motion, when the preview or the analysis is not in view, when the person leaves the conversation, on a reload or for a part added by asking: the part is simply there. An interrupted motion leaves the final state.

## Acceptance

1. The order is visible and the whole motion takes under 3 seconds from its start.
2. It plays once per press and never on scroll, reload or reopening.
3. With reduced motion no copy and no space appear.
4. When it ends nothing is left of it: no copy, no outline, and the state is that of ticket `02-after-add-in-the-conversation`.

## Constraints

- Motion in CSS as the board draws it; no animation library.
- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- Motion for Discard, Take it out or the full-size preview

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
