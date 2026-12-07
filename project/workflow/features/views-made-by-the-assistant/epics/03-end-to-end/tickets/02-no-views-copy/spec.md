# Ticket 02 · Copy of the Data segment when there are no views

Feature: `views-made-by-the-assistant` · Epic: `03-end-to-end` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `docs/decisions/0037-views-made-by-the-assistant.md` (the decision this feature builds)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/analyses/views.ts` (`NO_VIEWS_YET`) and `DataSegment.tsx`
- `docs/design/05-pending.md`, rows 98 and 270, and the format of the last rows

## Requirement

The Data segment says "No views yet. Views arrive in HFS through Sources and Transforms." when the Organization has no views. The second sentence is no longer true: the Assistant makes views. The copy becomes "No views yet." and a pending row records that this state is still not drawn.

## Acceptance

1. With no views, the Data segment shows exactly `No views yet.` and nothing about Sources or Transforms.
2. `VIEWS_UNAVAILABLE` and every other copy of that file are unchanged.
3. `docs/design/05-pending.md` ends with row 271: raised 2026-11-25 by `views-made-by-the-assistant`; the Data segment with no views is not drawn (row 98), the built copy is "No views yet." since the Assistant makes views (ADR 0037); decide the drawn state and whether it says the Assistant makes them; belongs to Analysis and Explore; open.

## Constraints

- Copy only; no layout, component or state is added (AGENTS.md rule 10).
- Row 271 goes at the end, in the file's format; no other row is edited.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Showing which views the Assistant made.
- Any change outside `apps/web/src/pages/analyses/` and the pending file.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization id and the ids of the flow; no protected health information, no value read from a resource, no secrets.
- Nothing committed; the report lists the files touched.
