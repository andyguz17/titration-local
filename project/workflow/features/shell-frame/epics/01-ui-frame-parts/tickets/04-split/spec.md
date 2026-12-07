# Ticket 04 · The split of conversation and artifact

Feature: `shell-frame` · Epic: `01-ui-frame-parts` · Size: M · Depends on: none

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` ("Behaviour", The split)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md` (the fidelity check)
- `docs/design/modules/00-shell/brief.md`, "Walkthrough and why" point 4
- `docs/design/mockups/conversation-first/project/Artifact-Open.dc.html` and `conversation-first.css` (`.cv-split`: 440 px and the rest)
- `packages/ui/src/components/list-detail/` (the closest existing two-pane pattern, for structure and stories)

## Requirement

`@helios/ui` gains the split container that `Artifact-Open.dc.html` draws: a conversation column 440 px wide on the left, with a body that scrolls and a foot docked at its bottom, and an artifact panel that takes the rest of the width. The column and the panel scroll independently. With no artifact panel the column takes the full width. The container fills the height it is given and never makes the page itself scroll.

## Acceptance

1. The catalog has a story "Patterns/Split › Default" (`Default`) with long content on both sides: at a 1440 px wide window the conversation column is 440 px wide and the panel starts where the column ends and reaches the right edge.
2. Scrolling the panel does not move the column, and scrolling the column's body does not move the panel.
3. The column's foot stays at the bottom of the column while its body scrolls.
4. A story "Patterns/Split › Artifact closed" (`ArtifactClosed`): there is no panel and the column takes the full width of the container.
5. The page (`document.scrollingElement`) does not scroll in either story.
6. The stories render in the dark theme with the dark tokens.

## Constraints

- The parts carry `data-slot` attributes `split`, `split-conversation`, `split-conversation-body`, `split-conversation-foot` and `split-artifact`, as other `@helios/ui` parts name their slots.
- The container owns layout only: it does not know what a conversation or an artifact is, and it draws no content of its own.
- No resize handle and no narrow-width behaviour: neither is drawn (pending row 215).
- Tokens only, no hex; the 440 px width is a token beside the sidebar and rail widths in the theme, with the consumer's copy in `apps/web/src/theme.css`.
- The fidelity check of ADR 0012 covers the split in light and dark.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Using the split on any page of `apps/web`; the rail that follows the page (`analysis-artifact`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and the fidelity run for the split are green; `pnpm --filter @titration/web check` stays green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
