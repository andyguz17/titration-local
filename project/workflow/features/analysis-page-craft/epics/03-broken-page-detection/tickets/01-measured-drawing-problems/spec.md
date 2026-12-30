# Ticket 01 · The renderer measures what is broken in a page's own drawing

Feature: `analysis-page-craft` · Epic: `03-broken-page-detection` · Size: M · Depends on: `02-server-page-check/03-assistant-drives-renderer`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `apps/web/src/artifact-frame/messages.ts` (`PartProblem`, `partsNamedInSource`, what may leave the frame), `packages/ui/src/page/bridge.ts`, `packages/ui/src/page/part-data.tsx`
- `apps/web/src/pages/conversation/checkAnalysisPage.ts` (`whyPartFails`, `passed`), `services/assistant/src/conversation/infrastructure/page-check.ts` (`nextStepOf`, `holdsAnswer`)
- `services/titration/playbooks/tests-pending-at-discharge/analyses/tests-pending-at-discharge/page.jsx` (a page of own drawing that overlaps on purpose and must pass)

## Requirement

Once a revision has settled, the renderer measures the page it drew, whatever markup it uses, and adds value-free problems to the `PageCheck`:

Errors (they fail the check and hold the answer):
- `nothing-drawn`: the page's area has no visible text and no visible mark.
- `invalid-geometry`: an SVG element has an attribute that is not a number where one is required (`NaN`, `undefined`, `Infinity`) or a path that cannot be parsed.
- `zero-size`: an `svg` or `canvas` the page placed has no width or no height.
- `script-error`: an uncaught error or an error-level console message while the page rendered.

Warnings (the model judges them; they never fail the check):
- `overlapping-text`: two visible text boxes intersect.
- `cut-content`: content is wider than the page's width or clipped by its container.

Each problem carries its kind, a count and, when the page source quotes it, the nearest `id` or line; never a value.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A page whose own `<svg>` has `<rect height={NaN}>` fails the check with `invalid-geometry`; the model is told the kind and the line.
2. A page that renders an empty `<div>` fails with `nothing-drawn`.
3. A page whose own script throws in an effect fails with `script-error`.
4. A page with two overlapping labels passes, and the check lists `overlapping-text` as a warning.
5. The TPAD page of `services/titration/playbooks/tests-pending-at-discharge` passes with no error.
6. No problem text contains a row value, a label read from data or a number other than a count or a line.

## Constraints

- Conservative by design: when in doubt it is a warning.
- Measured in the renderer after the page settled and its entry animations ended or 2 s passed, whichever is first.
- The list of problem kinds that may leave the frame is closed, as today's chart refusal rules are.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Judging looks.
- Vision: the gate never needs a picture.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
