# Ticket 01 · Name cell with kind icon

Feature: `library-page` · Epic: `03-library-page` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 9, 10)
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- `docs/design/mockups/conversation-first/project/Library.dc.html` and `conversation-first.css` (classes `cv-lib__name`, `cv-piece__ic`, `cv-kind--a`, `cv-kind--r`)
- `packages/ui/src/components/table` (the `library` density), `packages/ui/src/components/list-search` (`SearchHighlight`)

## Requirement

`@helios/ui` gains the part the Library row's first cell needs: a square kind icon (analysis or report tint), the name as the link, and a muted second line under it. It is a part of the existing table component family, exported from the package, with a story and the package's fidelity check against the artboard.

- The name can be rendered as a link by the caller and can carry highlighted search matches.
- Kinds: `analysis` and `report`, with the icons and tints of the artboard.

## Acceptance

1. The part is exported from `@helios/ui` and has a story showing an analysis row and a report row.
2. Sizes, gaps, type and colours match the artboard through tokens (fidelity check of the package).
3. No hex colour and no hand-written markup outside the library (the two greps of the ui skill return nothing).

## Constraints

- Tokens only; sentence case; no new dependency.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The page. Any other cell.

## Definition of done

- Tests for the new part pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and the exported name.
