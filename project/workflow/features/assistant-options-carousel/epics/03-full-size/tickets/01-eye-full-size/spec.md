# Ticket 01 · The eye: the option at full size

Feature: `assistant-options-carousel` · Epic: `03-full-size` · Size: M · Depends on: `02-options-in-conversation/02-box-in-conversation`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20, 21)
- `docs/modules/02-analysis/assistant-options-carousel/brief.md` (the decided behaviour; every text the product draws is under Behaviour)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-carousel/brief.md` (decisions table)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- `docs/modules/02-analysis/analysis-preview-full-size/brief.md` (the full size of a preview, board A19)
- `apps/web/src/stores/preview-full.ts`, `apps/web/src/pages/conversation/useFullPreview.ts`, `AnswerPreview.tsx` (`seeFull`), `ShownPageFrame.tsx`
- `apps/web/src/artifact-frame/frame/preview-block.tsx`, `frame/offer-source.ts` (`withPreviewPlace`), `messages.ts` (`FramePreview`)
- `packages/ui/src/components/proposal/` or wherever the dashed block of a preview at full size is drawn
- Boards `Options-Full.dc.html` (A41) and `Options-Ticked.dc.html` (A42)

## Requirement

The box of options is given the eye, and it shows the option in view at full size in the analysis with what a preview at full size uses today.

- **Opening.** The eye of the option in view draws that option in the page of the analysis, at the place the Assistant named for the choice, inside the dashed block of a preview at full size. If the panel is closed, on an earlier version or on Source, it opens on the latest version, Visual, and the page scrolls to the block. The eye shows as pressed.
- **The block.** Its label reads "Option · not in the analysis yet". Its foot has the line "Shown where it would go, with your data. Hover and filter it as any chart.", a tick box "Choose this option" and a button named "Close full size". It has no "Add to analysis" and no Discard.
- **One tick.** "Choose this option" shows the tick of that option in the box and changes it; a tick made in the box shows in the block.
- **Following.** While it is open, putting another option in view draws that one in the block. An option that is not possible, or with nothing to draw, in view: the block closes and that option has no eye.
- **Closing.** The eye again, "Close full size", an answer (add, add all, cancel), a message sent from the composer, leaving the conversation or opening another version. Closed, the page is as it was. It makes no version.
- A preview of an answer at full size behaves as today; opening one closes the other.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Pressing the eye shows, in the frame of the analysis, a block labelled "Option · not in the analysis yet" with a tick box "Choose this option" and a button "Close full size"; the eye has `aria-pressed="true"`.
2. With the block open, "Next option" changes what the block draws to the option now in view.
3. Ticking "Choose this option" makes the primary button of the box count one more; unticking the large option in the box unticks it in the block.
4. "Close full size" removes the block and the eye is no longer pressed; the version of the analysis did not change.
5. Pressing "Add the N chosen" with the block open removes the block.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"). Every text the person reads is the one the feature brief gives, word for word.
- The boards are followed strictly for layout, controls, states and the texts the product draws; the drawings, the names of the options and the Assistant's sentences on them are examples (rule 21). Never style, force or test the inside of a drawing.
- No test of looks: no assertion on colours, borders, shadows or class names.
- No mocked data, no examples and no magic strings in product code; reuse what exists.
- No timer or threshold to hide a loader.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The full size of a preview of an answer: unchanged.
- More options (epic 04), except that sending a message closes the block.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
