# Ticket 01 · Web service layer, reports store and routes

Feature: `report-workbook` · Epic: `02-library` · Size: M · Depends on: `01-reports-service/04-section-text-and-bindings`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/` ADR 0012, 0013, 0015
- `docs/design/modules/03-report/brief.md` v3 (walkthrough, States, Decision log)
- `apps/web/README.md`
- `apps/web/src/services/analyses/index.ts` and `index.test.ts`, `apps/web/src/services/titration/index.ts` and `contract.test.ts`, `apps/web/src/services/http/`
- `apps/web/src/stores/analyses.ts` and `analyses.test.ts`
- `apps/web/src/pages/analyses/` (the pattern: pages, tests by state, dark tests), `apps/web/src/shell/router.tsx`, `href.ts`, `routeParams.ts`, `permissions.ts`
- `apps/web/src/pages/reports/routes.tsx`, `ReportsLanding.tsx`

## Requirement

`apps/web/src/services/reports/` has one typed function per endpoint of the API contract (list reports, list report templates, list published analyses, list runs of an analysis, list outputs of a run, create report from template, get report, update section text), over the single HTTP client, with types aliased from the generated OpenAPI types. A `reports` store holds the open report, the section being edited and its unsaved text, because edits outlive a change of view inside the report. The routes exist: `/reports`, `/reports/new`, `/reports/:id` (redirects to the Editor for a draft and to the Document otherwise), `/reports/:id/editor`, `/reports/:id/document`; `href` builds them. `permissions.ts` knows `reports.create` and `reports.edit`.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. Each service function calls its path with the Organization header and returns the typed answer; a 404, 422 or 503 surfaces as the client's typed error with its `code`.
2. The contract test covers the Reports aliases against the generated types.
3. The store keeps the unsaved text of a section when the view changes from Editor to Document and back.
4. `/reports/:id` of a draft lands on `/reports/:id/editor`; an unknown id shows the page's not-found state as Analysis does.
5. `can('reports.create')` and `can('reports.edit')` answer through the same guard as the `analyses.*` actions.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A control of a later feature is rendered in its place, disabled, with the word "Later" (a choice in a list reads "Later release"); it never opens anything.
- Build only what the artboards draw; an undrawn state is reported as BLOCKED, never decided in code. Artboard copy that would be untrue in the product is replaced by honest existing wording and named in the report.
- Reports actions go through `can()` in `apps/web/src/shell/permissions.ts` (add `reports.*` actions beside `analyses.*`).
- Only `shell/` imports react-router; services never import React (`apps/web/README.md`).

## Out of scope

- Any page content beyond a routed placeholder for New report, Editor and Document (their tickets build them).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No hex colour, no hand-written interactive element where `@helios/ui` has one, no custom CSS in a page (ui skill checks).
- Nothing committed; the report lists the files touched.
