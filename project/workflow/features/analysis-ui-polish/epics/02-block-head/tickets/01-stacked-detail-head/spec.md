# Ticket 01 · Stacked list-detail header

Feature: `analysis-ui-polish` · Epic: `02-block-head` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 15)
- `.agents/skills/ui/SKILL.md` ("Composition", "Component library", "Checks"), `packages/ui/README.md` ("Work on it")
- `docs/design/mockups/analysis/Workbook-Editor.dc.html` and `Workbook-Editor-Actions.dc.html` (as epic 01 leaves them): the block head drawn in two lines
- `packages/ui/src/components/list-detail/list-detail.tsx` (`ListDetailHeader`, `ListDetailTitle`, `ListDetailActions`), `list-detail.fixture.tsx` (the block head around line 180), `list-detail.stories.tsx`, `list-detail.test.tsx`
- `.claude/workflow/features/analysis-ui-polish/brief.md`, decision 1

## Requirement

`@helios/ui` draws the block head the design decided, as a layout of the existing list-detail header:

- `ListDetailHeader` takes `layout`: `"row"` (today's head, the default, nothing changes for existing consumers) or `"stacked"`.
- A new part `ListDetailHeaderMeta` (data-slot `list-detail-header-meta`): a flex row, items centred, 10px gap, wrapping, that holds the `SectionLabel` and whatever status text or badges the page adds.
- In `stacked`: the first row lays `ListDetailHeaderMeta` on the left and `ListDetailActions` on the right (space between, 16px gap, min height 30px); `ListDetailActions` inside it never wraps (`flex-nowrap`, `whitespace-nowrap`); `ListDetailTitle` sits on the second row at full width with 6px above it; the 18px below the head is kept.
- The fixture `list-detail.fixture.tsx` draws the block head in the stacked layout with the actions the design draws (icon button "Remove from document" pressed, "Ask to add", "Code", "Run block", the ghost icon button "Block actions"); the story gains a "Stacked block head" example that references the artboard; the fidelity check of that fixture passes against the design-system preview or is re-baselined with the reason in the story.
- Tests in `list-detail.test.tsx`: `stacked header puts the title after the actions` (the title element follows the actions in DOM order) and `stacked header keeps meta and actions on the first row` (the meta part and the actions part share one parent that precedes the title).
- Exported from `@helios/ui` beside the other list-detail parts; `packages/ui/README.md`'s component table mentions the layout in the ListDetail line.

## Acceptance

1. `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; the two named tests exist and pass.
2. `pnpm --filter @helios/ui build` is green.
3. The default layout renders exactly as before: the existing list-detail tests pass unchanged.
4. `pnpm --filter @helios/ui fidelity -- --all` passes, or its failures are limited to the fixtures failing on `main` before the ticket (`home/Home-Dark`, `transforms/Main`).
5. No file under `apps/web` changes.

## Constraints

- Tokens, never hex; light and dark; keyboard focus ring from the library.
- The app composes, the library draws: no page-specific names in the library (no "block" in the prop names; the fixture may say "Remove from document" because the design draws it).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `apps/web` (ticket 02).
- Any change to the row layout or to `ListDetailActions` outside the stacked layout.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
