# Ticket 03 · The border folds into the rule on adding

Feature: `preview-eye-travel` · Epic: `02-the-movement` · Size: L · Depends on: `01-colours-of-what-is-new/02-mark-rule`, `02-the-movement/02-eye-travel`

## Read first

- `AGENTS.md` (rules 9, 10, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, points 15, 16 and 19 and Decision log v20
- `docs/modules/02-analysis/analysis-preview-full-size/brief.md`, "Leaving"; `docs/modules/02-analysis/analysis-add-from-preview/brief.md`, step 6 and "After the add"
- `docs/design/mockups/conversation-first/project/Preview-Added-After-Eye.dc.html` and `Preview-Pulled.dc.html`
- `docs/design/mockups/conversation-first/gen/after_demo/block5_motion.py`: the header and the steps give the approved times and curves
- `apps/web/README.md`, about lines 149 to 153
- `apps/web/src/stores/part-pull.ts`, `apps/web/src/pages/conversation/PartPull.tsx`, `AnswerPreview.tsx`, `apps/web/src/artifact-frame/frame/pull-space.ts`, `part-reveal.ts`, `main.tsx`, `apps/web/src/artifact-frame/useArtifactFrameHost.ts`
- `packages/ui/src/page/new-mark.tsx`, `apps/web/src/stores/assistant.ts` (`addPreview`, about lines 885 to 965)

## Requirement

When a preview is added, the words and the foot of its frame leave, the dashed border closes into a solid one of the same colours, folds to the left and is the rule of what is new, with one short glow; then the tag "New in version N" appears. It is the same after the travel of Add to analysis and with the preview already at full size, whichever of the two buttons is pressed. The figure is in the page the whole time and does not move. The border folds only when the new version is ready.

## Acceptance

1. Given a preview at full size, when the person presses Add to analysis in the frame, then nothing travels, the border folds to the left and the part has the rule and "New in version N"; in no picture taken meanwhile is the figure missing or in another place.
2. The same when Add to analysis is pressed in the box of the conversation while the preview is at full size.
3. Given a preview not at full size, when Add to analysis is pressed, then the travel ends in the same fold.
4. Given a version that takes long, then the part waits inside its frame, its buttons off, and folds when the version is ready.
5. Given an add that fails, then the frame is as before, says so above its foot, and its buttons work again.
6. After the fold the conversation shows "You added <name> to the analysis", "<name> added at the end · Take it out" and "Version N", and the version line "1 new in this version", as today.
7. It plays once: never on reload, on reopening the conversation or on going to another version and back.
8. With reduced motion the part has its rule and its tag at once.

## Constraints

- From the exploration, not proved: today, adding from full size takes the frame away before the new version is read, so the part probably blinks. The figure must not leave the page between the two.
- Exactly one version per add.
- Width, settled by the orchestrator from boards A15 and A45: the figure keeps the width it has inside the frame. Today a marked part is inset 18 px on the left only, so the figure would widen by 18 px on the right when the frame leaves: a marked part is inset 18 px on the right too. Say so in `docs/modules/02-analysis/analysis-new-mark/brief.md`, in the bullet about the rule.
- Colours only through the tokens of the design system (`--series-2`, `--series-5`, `--series-4`), never hex values; both themes.
- With `prefers-reduced-motion: reduce` the colours are still and nothing travels, opens or folds.
- No test of looks: no assertion on colours, borders, shadows, timings or CSS classes. Tests are deterministic, with no wall-clock bound.
- No new dependency. Follow the structure of the workspace; anything new is stated in the report.

## Out of scope

- A fold for a part the Assistant adds by itself, or for an option that is chosen: they only have the rule.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that states the old behaviour is changed, not deleted without a replacement.
- `check` and `test` of every workspace touched are green (`pnpm --filter @titration/web …`, `pnpm --filter @helios/ui …`).
- READMEs that describe the changed behaviour are true again (AGENTS.md rule 13).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
