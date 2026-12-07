# Ticket 01 · Source: the files of an analysis

Feature: `analysis-artifact` · Epic: `08-source` · Size: S · Depends on: `05-panel/01-panel-open-close`, `01-page-frame/04-product-parts`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md` ("Conversation pages", "Client tools", "Stores", "Titration types")
- `docs/design/modules/02-analysis/brief.md` (walkthrough 7)
- `docs/design/mockups/conversation-first/project/Artifact-Source.dc.html`
- `packages/ui`: `FileTabs`, `CodeBlock` (`@helios/ui/code`), `Segmented`

## Requirement

Use case: **ShowAnalysisSource**.

The header's Visual and Source switch the body of the panel. Source shows `FileTabs` with one file for the page, named "Page", and one per calculation, named by its name with its language beside it ("totals · SQL", "by_week · Python"), in the order the analysis lists them; below, the selected file in the library's read-only `CodeBlock` with line numbers. The page is selected first.

The view is part of the address (`view=source`), so a reload and the browser's back keep it; a file is not. Source works the same on any page analysis, with or without a page that renders: an analysis with no page lists its calculations only, and one with nothing says "Nothing is written yet."

Switching to Source does not unload the page: going back to Visual shows it as it was, without asking titration again.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the test analysis open, when Source is picked, then the files are "Page", "totals · SQL", "echo · SQL" and "boom · Python", the page's code is shown with line numbers and holds `useCalculation("totals")`, and the address has `view=source`.
2. Given "totals · SQL" is picked, then its code is shown and holds `select count(*)`.
3. Nothing in the panel accepts typing and there is no "Edit" and no "About".
4. Given Visual is picked, then the page is shown with its numbers and no request for a calculation is sent.
5. Given an analysis whose page cannot be shown, then Source still shows its files.

## Constraints

- Read-only: `CodeBlock`, never the code editor.
- Visual and Source are the square `Segmented` control.
- The code is shown as stored; nothing is formatted or changed in the browser.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- History as a third view (`analysis-versions`).
- The guide and the working notes of a playbook (`playbook-studio`).
- Copy, download or search in a file.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
