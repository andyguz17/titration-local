# Ticket 03 · The list of what a page may import

Feature: `analysis-artifact` · Epic: `01-page-frame` · Size: S · Depends on: `01-page-frame/02-page-kit`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 13)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/scripts/chart-schema.mjs` and `packages/ui/src/components/chart/chart-catalog.ts` (`chartCatalogDocument`): the pattern to copy
- `packages/ui/package.json` (scripts `build` and `check`)

## Requirement

`packages/ui/schemas/page-scope.v1.json` is generated from the library, never written by hand, the way `chart-catalog.v1.json` is: a `pageScopeDocument()` in the source, written by the same script on `build` and compared on `check`.

The document: `schemaVersion` 1; `modules`, the modules a page may import, each with `name` and `exports`: `react` with the hooks and helpers a page may use (`useState`, `useMemo`, `useEffect`, `useRef`, `useCallback`, `Fragment`), and `@helios/ui/page` with every export of ticket `02-page-kit`, each with `kind` (`component` or `hook`), a one-line `use` and its `props` (`name`, `type`, `required`, `description`); `chartKinds`, the kinds of the chart catalog a `Chart` accepts; `forbidden`, the syntax a page may not contain, as ADR 0035 point 5 lists it.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the built library, then `packages/ui/schemas/page-scope.v1.json` exists with `schemaVersion` 1 and two modules, `react` and `@helios/ui/page`.
2. The export names of the module `@helios/ui/page` in the document equal the exports of `packages/ui/dist/page.js`, except `PageBridge`.
3. `chartKinds` equals the kinds of `chart-catalog.v1.json`.
4. Given the committed file differs from what the source generates, then `pnpm --filter @helios/ui check` fails and names the build command.

## Constraints

- The file is generated and committed; the README says it is never edited by hand.
- `PageBridge` is not offered to a page.
- It is an offer of what exists, not a list of allowed elements: a page may write markup and components of its own (ADR 0035 point 5).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reading the file in titration (`02-analysis-model/03-write-page`) or in the Assistant (`04-assistant-authoring/02-authoring-skill`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
