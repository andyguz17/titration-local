# Ticket 02 · Page landings

Feature: `shell-frame` · Epic: `02-navigation` · Size: M · Depends on: `02-navigation/01-route-table`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: "Each entry lands on the module's `PageHead`"; States: Empty)
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` (decision 7, pending row 62)
- `docs/design/modules/01-home/brief.md` walkthrough point 1 (the greeting head) and `docs/design/mockups/home/` main artboard's `<h1>`
- `docs/design/01-design-system.md` §8 copy guidelines
- `packages/ui/src/index.ts` (`PageHead`, `PageHeadIdentity`, `PageHeadTitle`, `PageHeadDescription`)
- `apps/web/src/shell/entries.ts`, `apps/web/src/pages/*/routes.tsx` as ticket 01 left them

## Requirement

Each of the twelve page folders under `apps/web/src/pages/<id>/` has a landing component (`<Id>Landing.tsx`, for example `SourcesLanding.tsx`) that renders the module's `PageHead` with the entry's `head` as title and nothing below it (the body is empty until the module's features land), and `routes.tsx` points the entry's route at it. Home is the exception: its title is a greeting, "Good morning, <first name>" before 12:00 local time, "Good afternoon, <first name>" from 12:00 to 17:59, "Good evening, <first name>" from 18:00; the first name comes from the `session` store (ticket 03; until it lands, read it from the app configuration file the same ticket defines, `apps/web/src/app.config.ts`, which this ticket may create with the fields `organizationName`, `user.name`, `user.email`, `user.initials` and `access` lines if it does not exist yet). The greeting function lives in `pages/home/greeting.ts` and takes the hour as a parameter so it is unit-tested for the three bands and the two boundaries (12 and 18).

## Acceptance

1. Given the dev server, when the person opens each path of the entries table except `/`, then the centre shows exactly one heading, equal to the entry's label (Analyses, Reports, CDS Hooks, Tasks, Sources, Transforms, Monitoring, View definitions, FHIR SQL queries, FHIR SQL views, Admin), and no other content inside `main`.
2. Given the dev server at 09:00 local time (or the greeting function with hour 9), when Home opens, then the heading reads "Good morning, Maya".
3. Given hours 12 and 17, when the greeting function runs, then it returns "Good afternoon, Maya"; given 18 and 23, "Good evening, Maya"; given 0 and 11, "Good morning, Maya" (unit test).
4. Given `apps/web/src/pages/`, when it is listed, then it has exactly twelve folders named by entry id, each with `routes.tsx` and a landing component.

## Constraints

- Titles exactly as the entries table writes them; CDS Hooks is "CDS Hooks" (the mockup's heading), never "Hooks list".
- Only `PageHead` parts from `@helios/ui`; no hand-written heading markup, no placeholder text, no "coming soon".
- Pages import nothing from `react-router`; `AppLink` and `href` from the shell if a link is ever needed (none is, here).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any module content, descriptions or actions in the page head; the sidebar; the session store itself beyond the configuration file.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
