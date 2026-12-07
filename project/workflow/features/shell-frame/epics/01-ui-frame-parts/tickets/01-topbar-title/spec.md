# Ticket 01 · A title in the top bar

Feature: `shell-frame` · Epic: `01-ui-frame-parts` · Size: S · Depends on: none

## Read first

- `docs/modules/00-shell/shell-frame/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md` (the fidelity check)
- `docs/design/modules/00-shell/brief.md`, "Walkthrough and why" point 3
- `docs/design/mockups/conversation-first/project/Artifact-Open.dc.html` and `conversation-first.css` (the title in the top bar)
- `packages/ui/src/components/topbar/` (component, stories, tests), `packages/ui/README.md`

## Requirement

The top bar of `@helios/ui` gains a title slot at its left, as `Artifact-Open.dc.html` draws it: one line, cut with an ellipsis when it does not fit, never pushing the tools out. A top bar without a title looks as it does today, with the tools at the right.

## Acceptance

1. The catalog has a story "Patterns/Topbar › With title" (`WithTitle`) whose top bar shows the title "Pending tests at discharge" at the left and the theme toggle and the avatar at the right.
2. A story "Patterns/Topbar › Long title" (`LongTitle`) shows a title longer than the bar on one line, cut with an ellipsis; the tools stay visible.
3. The existing story "Default" still renders with no title.
4. Both new stories render in the dark theme with the dark tokens.

## Constraints

- Extend the existing top bar; no parallel component. Export the new part from the package's entry as the other top bar parts are.
- Tokens only, no hex. The header comment of the top bar that says it has no title is rewritten (rule 13).
- The fidelity check of ADR 0012 covers the title in light and dark.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The bell (ticket 02). Any change in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and the fidelity run for the top bar are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
