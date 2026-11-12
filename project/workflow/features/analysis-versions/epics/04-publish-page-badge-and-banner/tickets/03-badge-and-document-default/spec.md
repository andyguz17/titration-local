# Ticket 03 · The badge and the Document by default

Feature: `analysis-versions` · Epic: `04-publish-page-badge-and-banner` · Size: S · Depends on: `03-publish-and-deprecate-in-the-service/01-lifecycle-three-states`, `04-publish-page-badge-and-banner/01-publish-page`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` ("Scope": lifecycle badge, Document default)
- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, point 7 (Document by default once published) and row 21 (index on the left)
- `apps/web/src/pages/analyses/lifecycle.ts`, `AnalysisDefaultPage.tsx`, `AnalysisDocument.tsx`, `AnalysesLanding.tsx`
- `packages/ui/src/components/lifecycle-badge/lifecycle-badge.tsx`

## Requirement

- `BADGE_STATE` maps exactly `draft`, `published`, `deprecated`; the generated types no longer have `validated` or `hook-enabled`. In `@helios/ui`, `LifecycleBadge` keeps its Report states and drops `validated` and `hook` from the analysis set only if nothing else uses them (check callers; if Report's brief still needs `validated`, keep the state in the component and remove only the analysis mapping); say in the report what was done.
- `/analyses/:id` opens the Document when the lifecycle is `published` or `deprecated`, the Editor when `draft` (today's rule uses "not draft"; keep it and make the tests name the three states).
- The Document's source line names the published version: "{title} · {publishedVersion} · run {runId} · data as of {dataAsOf}"; for a draft it names `latestVersion` or reads "no version saved" in its place.
- The library (`AnalysesLanding`) shows the three statuses in its Status column with the badge, and its status filter, if present, offers exactly Draft, Published, Deprecated.

## Acceptance

1. Opening `/analyses/pending-by-weekday` (draft) lands on the Editor; opening `/analyses/pending-tests-riverside` (published) lands on the Document whose source line contains "1.0".
2. After publishing a draft (ticket 01), its `/analyses/{id}` lands on the Document.
3. The library shows Draft, Published and Deprecated badges and no other state; the OpenAPI-generated type has three values (`pnpm --filter @titration/web check` passes with the mapping of exactly three).
4. Storybook's LifecycleBadge story still renders every remaining state.

## Constraints

- One place for the lifecycle mapping (AGENTS.md rule 3).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The banner (ticket 02).

## Definition of done

- Tests for the default view per state, the source line and the library statuses pass; the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; `@helios/ui` checks green if touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
