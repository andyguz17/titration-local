# Ticket 03 · Loading and per-section errors

Feature: `home-page` · Epic: `04-home-sections` · Size: M · Depends on: `04-home-sections/01-needs-you`, `04-home-sections/02-margin`

## Read first

- `docs/modules/01-home/home-page/brief.md` ("States": Loading, Error, Unavailable)
- `docs/design/modules/01-home/brief.md` ("States")
- `docs/design/05-pending.md` row 65 (interim copy)
- `docs/design/mockups/home/Home-States.dc.html` (H5, the loading skeleton)
- `AGENTS.md` (rules 9, 10)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/home/`, `apps/web/src/stores/home.ts`

## Requirement

Every Home section renders its own loading and error states from its store status; one never blocks another:

- Loading: the section header (title, and no count until loaded) renders at once; under it skeleton bars, no shimmer: `AttentionRowSkeleton` rows for Needs you, `Skeleton` lines for Pick up and Coming up, as H5 draws.
- Error: inside the section, under its header, one muted sentence and a "Retry" button that reloads only that section:
  - Needs you: "Could not load what needs you."
  - Pick up where you left off: "Could not load your recent items."
  - Coming up: "Could not load scheduled runs."
  - (The data line's notice exists from `03-web-connection/03-page-head`.)
- While a retried section loads it shows its skeleton again.
- Tests: for each section, loading shows skeletons and the title; error shows the sentence and Retry; Retry calls the store for that section only; one section in error while the others are ready.

## Acceptance

1. With the service stopped, Home shows the greeting, the three section titles, the three sentences above and a Retry in each.
2. After starting the service, Retry in Coming up fills Coming up only; the other two still show their notice until their own Retry.
3. `pnpm --filter @titration/web test` includes passing tests for the loading state of each section.
4. `pnpm --filter @titration/web check` and `test` exit 0.

## Constraints

- Only `@helios/ui` exports (`SectionNote` or `SectionQuiet` for the sentence, `Button`, `Skeleton`, `AttentionRowSkeleton`); if no export fits the notice, add it in `packages/ui` with a test and mark the state `inferred` (ADR 0012).
- No modal, no toast, no page-level error; no automatic retry.
- Copy exactly as above (pending row 65).

## Out of scope

- Quiet and empty states (pending row 67).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
