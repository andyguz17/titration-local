# Ticket 01 · A Markdown writing surface in the component library

Feature: `report-workbook` · Epic: `05-source` · Size: L · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md` (component gaps are fixed in `packages/ui` with a fidelity check; line 76 names this gap)
- `docs/decisions/` ADR 0012
- `docs/design/mockups/report/`: `Editor-Source.dc.html`
- `docs/design/mockups/report/build_report.py`, `b_source` and the `.rp-md*` and `.rp-tok` rules (the look)
- `packages/ui/README.md`, `packages/ui/src/index.ts`, `packages/ui/src/components/rich-text/`, an existing component folder with its story and test as the pattern

## Requirement

A new component of `@helios/ui`, exported from the package index, for writing Markdown by hand as prose: proportional type at reading size, no line numbers, no gutter. It takes the Markdown text and reports changes (controlled), supports a read-only state and a placeholder, and exposes inserting text at the cursor. It dresses the text without changing it: Markdown marks (`#`, `**`, `*`, list markers, link brackets) in muted grey with their text styled (heading weight, bold, italic); a `{{…}}` token as a soft monospace chip; a line that starts with `::table` or `::figure` as one element line with the icon of its kind and its words; a token or element line the consumer marks as unknown (a list of refs passed in) underlined as a problem. It is keyboard accessible, has an accessible name, and follows the theme tokens in light and dark. It has a Storybook story with the artboard's section and tests.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. The component is exported from `@helios/ui` and renders a given Markdown text unchanged: what it reports on change is exactly what was typed.
2. A `{{summary.pending_rate}}` token renders as a chip; a `::table by_provider · title "Top 5"` line renders as an element line with the table icon; a heading line shows its `###` in muted grey.
3. A ref passed as unknown is marked as a problem.
4. Insert-at-cursor puts the given text where the cursor is and reports the change.
5. Read-only shows the text and accepts no typing.
6. The story exists and renders in light and dark; the package check and tests pass.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- This is not the code editor: do not import from `@helios/ui/code` and do not add it to that entry point.
- Tokens only, never hex; no new dependency unless the workspace cannot do it, and then name it and its licence in the report.
- Component folder, story and test names follow the neighbours in `packages/ui/src/components/`; name the component `MarkdownSource`.

## Out of scope

- Any Report page (ticket 02).
- Rendering Markdown to a document (the library's `RichText` does that).
- Autocomplete of tokens.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No hex colour, no hand-written interactive element where `@helios/ui` has one, no custom CSS in a page (ui skill checks).
- Nothing committed; the report lists the files touched.
