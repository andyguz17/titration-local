# Ticket 02 · A test keeps the standard

Feature: `ui-standard-buttons` · Epic: `05-guard-and-docs` · Size: S · Depends on: `02-library-controls/04-artifact-and-report-controls`, `03-floating-pieces/01-flat-floating-pieces`, `04-pages/01-page-buttons`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `packages/ui/src/components/button/button.test.tsx`, `icon-button/icon-button.test.tsx` (how the library tests a rule through tokens)
- `apps/web/src/shell/boundary.test.ts` (an existing test that guards a rule over source files)
- `AGENTS.md` rule 20 (tests guard rules, not today's shape)

## Requirement

A test of `@helios/ui` guards the rule "no control sets a corner or a shadow of its own". It fails when a component of the library, outside its stories, fixtures and tests, writes a corner by hand (a pixel value in brackets, a named Tailwind radius, `rounded-full`) or a shadow utility, instead of the corner tokens and no shadow. The avatar is the one named exception for the circle. The message of a failure names the file, the line and the rule. The test passes on the finished feature with no other exception; a hit it finds is fixed in its component, not listed.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the finished feature, when `pnpm --filter @helios/ui test` runs, then it is green and its output lists a test about the standard of corners and shadows.
2. Given a component that gets `rounded-full` or a shadow utility, then that test fails naming the file (stated in the implementer's report with the output of a temporary edit, reverted).

## Constraints

- One test file, no new dependency, no lint tool, no CI workflow change.
- Exceptions are a short named list in the test with the reason of each (the avatar: product owner, 2026-12-15); a corner of 2 px on a mark inside a chart or a link is allowed because it is under the standard, and the test says so.
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

- Settled in execute, 2026-12-15 (replaces "no other exception" in the Requirement): round marks that are not controls (status and legend dots, spinner, radio, bar tracks, scrollbar, numbered step, the orb) stay round, because the rule is about controls. Each exception is the file plus the number of `rounded-full` it may hold, never the whole file, so a pill added to an excepted file (above all `button.tsx`) still fails. The orb keeps the glow its board draws (`.cv-orb::before` in `conversation-first.css`; `standard.css` does not touch it): one named shadow exception.

## Out of scope

- A check over `apps/web` (the `ui` skill's grep stays a manual check).
- A check of fills or colours.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
