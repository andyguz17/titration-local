# Ticket 03 · New analysis without templates

Feature: `analysis-one-shot` · Epic: `02-honest-start` · Size: S · Depends on: `02-honest-start/01-templates-from-the-service`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, point 2 (New analysis) and the UX rules on list-and-detail
- `apps/web/src/pages/analyses/NewAnalysis.tsx`, `NewAnalysisList.tsx`, `TemplateDetail.tsx`, `SetItUpForm.tsx`, `DescribeDetail.tsx`, `DataDetail.tsx`, `new-analysis.ts` and the tests `NewAnalysis*.test.tsx`
- `apps/web/src/services/analyses/index.ts` (the generated types; `ListAnalysisTemplates` after ticket 01)
- `apps/web/src/pages/home/StartHere.tsx` (already template-agnostic; unchanged)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/brief.md` (decision 3)

## Requirement

New analysis lists its templates from `GET /analyses/templates`. When the list is empty, the left list has a single group with two items in this order: **Describe it to the Assistant**, **Start from the data**; the Describe it detail is selected on open (and `?start=describe` keeps working). When the list has items, a **Templates · N** group comes first with one row per template (name and description) and the two ways to start follow under "Without a template", as the design draws it; selecting a template shows its name, description and the existing Set it up form.

Removed: the hard-coded template name and "used by 14 organizations" meta, the four "Later release" entries, and the note that templates are maintained by Titration and not edited by the Organization. While templates load, the two ways to start render at once (the group appears when the answer arrives); if the request fails, the page still shows the two ways and no error band, since nothing is lost. Tests cover the empty list, a list with one template, the failing request, and the default selection.

## Acceptance

1. Given the service answers `{ "items": [] }`, when the person opens `/analyses/new`, then the list shows exactly "Describe it to the Assistant" then "Start from the data", Describe it selected, and no text "Templates", "Later release", "used by" or "maintained by Titration" anywhere on the page.
2. Given the service answers one template, when the page opens, then a group "Templates · 1" lists it first, "Without a template" lists the two ways, and selecting the template shows Set it up.
3. Given the templates request fails, when the page opens, then the two ways render and the page shows no error.
4. `?start=describe` and the Home Start here links still land on Describe it.

## Constraints

- Vocabulary from the brief: "Describe it to the Assistant", "Start from the data", "Templates", "Without a template"; never "chat".
- No modal, no card; list-and-detail as today.
- The web reads only the generated types from the OpenAPI document (ADR 0015).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Creating templates or any template action.
- Changing Describe it or Start from the data details.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
