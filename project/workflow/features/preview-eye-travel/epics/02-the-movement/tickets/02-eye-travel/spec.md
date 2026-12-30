# Ticket 02 · The eye travels and lands as a preview

Feature: `preview-eye-travel` · Epic: `02-the-movement` · Size: L · Depends on: `02-the-movement/01-add-travel`

## Read first

- `AGENTS.md` (rules 9, 10, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, points 15, 16 and 19 and Decision log v20
- `docs/modules/02-analysis/analysis-preview-full-size/brief.md`, "The travel (A44)", "Opening, in full", "Leaving"
- `docs/design/mockups/conversation-first/project/Preview-Eye-Travel.dc.html`
- `docs/design/mockups/conversation-first/gen/after_demo/block5_motion.py`: the header and the steps give the approved times and curves
- `apps/web/README.md`, about lines 149 to 153
- `apps/web/src/stores/part-pull.ts`, `apps/web/src/pages/conversation/PartPull.tsx`, `AnswerPreview.tsx`, `apps/web/src/artifact-frame/frame/pull-space.ts`, `part-reveal.ts`, `main.tsx`, `apps/web/src/artifact-frame/useArtifactFrameHost.ts`
- `apps/web/src/pages/conversation/useFullPreview.ts`, `useFullOption.ts`, `apps/web/src/stores/preview-full.ts`, `AnalysisPageFrame.tsx`
- `apps/web/src/shell/ConversationPreviewFull.test.tsx`

## Requirement

Pressing the eye of a preview plays the travel of Add to analysis and ends with the part at full size inside its frame, as a preview: the words and the foot of the frame appear when the copy is in. No version is made. The space takes the size of the whole frame, foot included, so nothing below moves when the copy lands. The part in the frame shows the current choices of the page, also if they changed.

## Acceptance

1. Given a preview and the latest version in the Visual view beside it, when the person presses the eye, then the preview travels to the end of the page and stays inside the frame "Preview · not in the analysis yet"; the eye shows as pressed and the conversation says "It is open at full size on the right, where it would go."
2. The version line is the same, and the list of versions has no new one.
3. When the eye is pressed again, or Discard, during the travel, then the copy and the space are gone at once and, for Discard, the conversation says "Preview discarded".
4. When the eye of another preview is pressed, during the travel or after it, then the first is gone at once and the second travels.
5. When the eye is pressed again after landing, then the frame leaves at once, with no motion.
6. Given the analysis closed, or an earlier version or Source on the right, when the eye is pressed, then the newest version opens in the Visual view and the part appears in its frame with no travel.
7. A part that takes long, or fails, at full size shows inside the frame what it shows today, and the travel still ends.
8. The eye of an option of the Assistant draws it at once, as today.
9. With reduced motion the part is in its frame at once.

## Constraints

- Known traps from the exploration: loading the same page again does not close the space of a pull; a pull of the eye has no new version, so what ends the travel today (a new version read or drawn) never comes and it needs its own end; the space is sized today for the bare part and the frame is taller; the press motion aims at the last button of the foot, which is Add, not the eye; `open-space` accepts only a positive whole height; a change in the shared holder of previews reaches the options too.
- Leaving the conversation during the travel leaves nothing behind.
- Colours only through the tokens of the design system (`--series-2`, `--series-5`, `--series-4`), never hex values; both themes.
- With `prefers-reduced-motion: reduce` the colours are still and nothing travels, opens or folds.
- No test of looks: no assertion on colours, borders, shadows, timings or CSS classes. Tests are deterministic, with no wall-clock bound.
- No new dependency. Follow the structure of the workspace; anything new is stated in the report.

## Out of scope

- What happens on Add to analysis after the eye: next ticket. No travel back on closing.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that states the old behaviour is changed, not deleted without a replacement.
- `check` and `test` of every workspace touched are green (`pnpm --filter @titration/web …`, `pnpm --filter @helios/ui …`).
- READMEs that describe the changed behaviour are true again (AGENTS.md rule 13).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
