# Ticket 03 · The chosen options travel, and the frame waits

Feature: `preview-eye-travel` · Epic: `03-adding-the-chosen` · Size: L · Depends on: `02-the-movement/03-border-folds`, `03-adding-the-chosen/02-page-goes-to-them`

## Read first

- `AGENTS.md` (rules 9, 10, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, points 15, 16 and 19 and Decision log v20
- `docs/modules/02-analysis/assistant-options-carousel/brief.md`, "Adding the chosen, in motion"
- `/home/andres/Helios/titration/.claude/workflow/features/options-add-feedback/handoff.md`, "Findings from the code": read, not reproduced; confirm the cause before fixing
- `gh issue view 778`
- `docs/design/mockups/conversation-first/project/Options-Adding.dc.html`
- `docs/design/mockups/conversation-first/gen/after_demo/block5_motion.py`: the header and the steps give the approved times and curves
- `apps/web/README.md`, about lines 149 to 153
- `apps/web/src/stores/part-pull.ts`, `apps/web/src/pages/conversation/PartPull.tsx`, `AnswerPreview.tsx`, `apps/web/src/artifact-frame/frame/pull-space.ts`, `part-reveal.ts`, `main.tsx`, `apps/web/src/artifact-frame/useArtifactFrameHost.ts`
- `docs/design/mockups/conversation-first/gen/after_demo/block6_motion.py`: times and curves

## Requirement

At the click a space opens at the place of the options, inside the dashed frame, labelled "Being added to the analysis". Each chosen option travels to it from the box, one after another and growing to its real size: the one in view from its large drawing, the others from their small ones. The box goes. The frame keeps turning, with the options in it, until the version is drawn; then it folds into the rule as for a preview. It reuses the travel, the frame and the fold of the preview.

## Acceptance

1. Given two ticked options and the latest version in Visual, when they are added, then both travel to one frame, one after another, and stay there, while the frame reads "Being added to the analysis".
2. The frame stays until the version is drawn, for as long as it takes, and folds into the rule; the tag "New in version N" appears. The figures do not leave the page between the two.
3. "Add all N" does the same with all that can be drawn.
4. Given an add that fails after they travelled, then the frame closes, the page is as it was, and the turn says it failed, with Retry. The box does not come back.
5. Given an answer that cannot be sent, then the frame closes and the box stays with "Not sent".
6. Options with nothing to draw do not travel, and no empty frame waits for them: the work line says it.
7. Given an earlier version, Source, or the analysis closed, then nothing travels; the parts appear with their mark.
8. If the eye had an option at full size, that frame gives way to this one with no jump.
9. The Assistant may word or place the parts in its own way: what the version draws replaces what waited, and the frame never stays behind.
10. With reduced motion nothing travels nor turns.

## Constraints

- One set of pieces for previews and options: extend what the earlier tickets built, never copy it.
- A small drawing that is out of view in its strip starts from the edge of the box where it is.
- Leaving the conversation while it waits leaves nothing behind, and coming back shows the work line or the new version.
- Colours only through the tokens of the design system (`--series-2`, `--series-5`, `--series-4`), never hex values; both themes.
- With `prefers-reduced-motion: reduce` the colours are still and nothing travels, opens or folds.
- No test of looks: no assertion on colours, borders, shadows, timings or CSS classes. Tests are deterministic, with no wall-clock bound.
- No new dependency. Follow the structure of the workspace; anything new is stated in the report.

## Out of scope

- The box coming back with its ticks after a failure (decision 16). What a reload finds (pending row 376).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that states the old behaviour is changed, not deleted without a replacement.
- `check` and `test` of every workspace touched are green (`pnpm --filter @titration/web …`, `pnpm --filter @helios/ui …`).
- READMEs that describe the changed behaviour are true again (AGENTS.md rule 13).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
