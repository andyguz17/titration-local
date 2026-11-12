# Ticket 01 · The Plan step spinner

Feature: `plan-feedback` · Epic: `03-one-plan-card` · Size: S · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/plan-feedback/brief.md`
- `AGENTS.md` (rules 1, 2, 10, 13)
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` (fixtures and fidelity)
- `docs/design/mockups/analysis/Workbook-Task.dc.html` (step 2 with the spinner in the glyph column, 14 px, accent on a soft ring) and `Plan-Asking.dc.html` (the asking step: triangle, no spinner)
- `packages/ui/src/components/plan/plan.tsx` (`RunningGlyph`, `PlanStepIndicator`, `stepIcons`), `plan.fixture.tsx`, `plan.stories.tsx`, `plan.test.tsx`; `packages/ui/src/components/spinner/spinner.tsx`

## Requirement

A running `PlanStep` shows the dock's spinner where its check will land.

- `PlanStepIndicator` with `state="running"` renders `Spinner` (14 px, 1.5 px border, the accent on the soft accent ring, as the artboard's `.tn-plan__step > span:first-child .spinner` rule) in the 18 px glyph column, aligned like the other glyphs; the screen-reader label stays "In progress".
- `RunningGlyph` is removed; the comment at the top of the file says the running glyph is the spinner, as drawn on the Analysis canvas v25.
- Pending keeps the small circle, done the check, asking the triangle; nothing else changes.
- Reduced motion: the bundle's rule stops the animation; no extra code unless the `Spinner` lacks it.
- Fixture: the running step uses the spinner so the fidelity check compares against the design-system preview; stories updated; tests assert the running step renders the spinner and the sr-only label.

## Acceptance

1. Given a `PlanStep` with `state="running"`, when rendered, then it contains a `Spinner` element (`data-slot="spinner"` or the component's own marker) and the text "In progress" for screen readers; no `<circle r="3.5">` glyph.
2. Given `pnpm --filter @helios/ui fidelity -- --all`, then the Plan stories pass.

## Constraints

- Tokens only; no size or colour outside the design-system rule.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web composition of the card (tickets 02–04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `test` and `build` are green; fidelity passes except the two known pre-existing failures.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
