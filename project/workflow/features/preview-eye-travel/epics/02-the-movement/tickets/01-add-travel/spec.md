# Ticket 01 · The travel of Add to analysis with the colours

Feature: `preview-eye-travel` · Epic: `02-the-movement` · Size: M · Depends on: `01-colours-of-what-is-new/01-preview-frame`

## Read first

- `AGENTS.md` (rules 9, 10, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, points 15, 16 and 19 and Decision log v20
- `docs/modules/02-analysis/analysis-add-from-preview/brief.md`, "The motion of A15"
- `docs/design/mockups/conversation-first/project/Preview-Pulled.dc.html`
- `docs/design/mockups/conversation-first/gen/after_demo/block5_motion.py`: the header and the steps give the approved times and curves
- `apps/web/README.md`, about lines 149 to 153
- `apps/web/src/stores/part-pull.ts`, `apps/web/src/pages/conversation/PartPull.tsx`, `AnswerPreview.tsx`, `apps/web/src/artifact-frame/frame/pull-space.ts`, `part-reveal.ts`, `main.tsx`, `apps/web/src/artifact-frame/useArtifactFrameHost.ts`

## Requirement

Add to analysis plays the travel as board A15 draws it: the space that opens in the page has the dashed frame of a preview, without its words nor its foot, and the copy that travels has a thin border of the three colours. The copy arrives inside that space with the same air round the figure as a preview at full size, so the figure is where it will stay. There is no trail of light.

## Acceptance

1. Given a preview and the analysis beside it, when the person presses Add to analysis, then a dashed space of three colours opens at the end of the page, the copy lifts off the conversation, travels, grows and settles in it, and the part is in the page.
2. The figure of the copy ends where the figure of the part is: no jump when the copy leaves.
3. The preview in the conversation dims while its copy travels.
4. Given the analysis closed, or an earlier version or Source on the right, then nothing travels and the part is added as today.
5. Given an add that fails, then the space closes, the preview is there as before and the failure is told as today.
6. With reduced motion nothing travels.

## Constraints

- The copy takes no clicks, and is hidden from screen readers.
- One travel at a time; it never plays on scroll, reload or reopening the conversation.
- Colours only through the tokens of the design system (`--series-2`, `--series-5`, `--series-4`), never hex values; both themes.
- With `prefers-reduced-motion: reduce` the colours are still and nothing travels, opens or folds.
- No test of looks: no assertion on colours, borders, shadows, timings or CSS classes. Tests are deterministic, with no wall-clock bound.
- No new dependency. Follow the structure of the workspace; anything new is stated in the report.

## Out of scope

- The eye: next ticket. The fold of the border: `03-border-folds`; until then the space leaves as today.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that states the old behaviour is changed, not deleted without a replacement.
- `check` and `test` of every workspace touched are green (`pnpm --filter @titration/web …`, `pnpm --filter @helios/ui …`).
- READMEs that describe the changed behaviour are true again (AGENTS.md rule 13).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
