# Ticket 03 · Home Start here

Feature: `analysis-plans` · Epic: `03-describe-it` · Size: S · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decision 11)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/01-home/brief.md` "States" (Empty) and "Start here"; `docs/design/mockups/home/Home-Empty.dc.html` (geometry only; the copy changes per pending row 122)
- `apps/web/src/pages/home/HomeLanding.tsx`, `NeedsYou.tsx`, `SectionState.tsx`, `apps/web/src/stores/home.ts`, `apps/web/src/stores/analyses.ts` (the library list), `packages/ui/src/components/card/card.tsx` (flat variant, the Start here panel geometry)
- `apps/web/src/shell/permissions.ts`, `apps/web/src/app.config.ts`

## Requirement

Home shows one Start here panel when the Organization has no analyses, instead of the empty sections.

- Condition: the analyses library of the Organization answers an empty list (through the web service layer, loaded with the Home sections). While loading, Home shows its loading state as today; on an error, the error state as today; the panel only when the list loaded empty.
- The panel, in the wide column in place of Needs you, Pick up where you left off and Coming up, with `Card` flat variant: heading "Start here"; the line "Nothing here yet. Create your first analysis or describe it to the Assistant."; two buttons: "New analysis" (primary, to `/analyses/new`) and "Describe it to the Assistant" (secondary, to `/analyses/new?start=describe`), the second absent when the Assistant is disabled or unavailable. Both absent when the person lacks `analyses.create`; then the line reads "Nothing here yet." alone. The margin shows "Nothing yet" under its headings. The greeting and the data line stay as they are.
- Template names appear nowhere in the panel.
- Dark theme through tokens. Tests: panel shown with an empty list, hidden with one analysis, second button absent without the Assistant, buttons absent for a viewer, loading and error untouched.

## Acceptance

1. Given titration without sample analyses, when Home opens, then the wide column shows "Start here", the line "Nothing here yet. Create your first analysis or describe it to the Assistant.", the buttons "New analysis" and "Describe it to the Assistant", and no "Needs you" section; the margin says "Nothing yet".
2. Given that panel, when "Describe it to the Assistant" is pressed, then the browser is at `/analyses/new?start=describe` with Describe it selected (ticket 01) or, before ticket 01, at that URL.
3. Given titration with sample analyses, then Home shows no Start here panel.
4. Given the Assistant disabled, then only "New analysis" shows.

## Constraints

- No cards other than the `Card` flat variant the brief names for this panel; no template name.
- Vocabulary: "Assistant", "analysis".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The data line wording for the first receiving (home-page brief, pending row 67).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
