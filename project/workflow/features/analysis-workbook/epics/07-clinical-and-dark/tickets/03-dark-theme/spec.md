# Ticket 03 · Dark theme on every analyses page

Feature: `analysis-workbook` · Epic: `07-clinical-and-dark` · Size: S · Depends on: `06-document/01-document-view`, `05-data-segment/01-data-segment`, `07-clinical-and-dark/01-clinical-draft-review`, `04-new-analysis/02-start-from-the-data`

## Read first

- `AGENTS.md` (rules 1, 2, 10, 12, 13)
- `.agents/skills/ui/SKILL.md` (tokens, never hex; a gap is fixed in `packages/ui`)
- `docs/design/mockups/analysis/Workbook-Dark.dc.html`; `docs/design/05-pending.md` rows 56, 57
- `apps/web/src/stores/theme.ts`, `apps/web/src/pages/home/` (how the Home dark check was done: `/home/andres/Helios/titration/.claude/workflow/features/home-page/epics/04-home-sections/tickets/04-dark-check/spec.md`)
- `apps/web/src/pages/analyses/`, `packages/ui/src/components/code-editor/`, `chart/`

## Requirement

The library, New analysis, the Editor (block list, detail, code editor, tables, charts, stat tiles, the clinical draft, the bands, the confirmation box, the row menus) and the Document render correctly with `data-theme="dark"` or the `dark` class the theme store sets, matching `Workbook-Dark.dc.html`:

- Every colour comes from a token; the skill's grep for hex in `apps/web/src/pages/analyses/` finds nothing.
- A `@helios/ui` part that leaks a light value in dark (a border, a background, the code editor's gutter, a chart axis or series colour, a table stripe) is fixed in `packages/ui` with a story or a fidelity check, never patched in the app.
- The chart's series and grid use the theme's chart tokens in both themes; the clinical draft's muted text and the dimmed results keep the contrast pending row 57 asks for, using the tokens as they are (the token values themselves are the design system's; do not change them here).
- A page test renders each analyses page with the dark class and asserts no inline light colour; the manual comparison with the artboard is the validation.

## Acceptance

1. Given the theme toggled to dark, when the library, New analysis (both sides), the Editor with block 6 selected and the code open, the Editor with block 1 (clinical draft), the Data segment and the Document are opened, then every surface, text, border, table, chart, stat tile, band, menu and dialog follows the dark theme; no white or light patch.
2. Given the grep for hex colours in `apps/web/src/pages/analyses/`, then no match.
3. Given a fix landed in `packages/ui`, then its story renders in both themes and `pnpm --filter @helios/ui check` and `test` are green.

## Constraints

- Tokens only; no page-specific dark rules; fixes in `packages/ui`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing token values (design system).
- Pages outside Analyses.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: the dark render test per page.
- `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test` and, if `packages/ui` changed, `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
