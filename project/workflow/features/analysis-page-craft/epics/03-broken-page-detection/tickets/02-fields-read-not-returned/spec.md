# Ticket 02 · Any read of a field the calculation does not return is reported

Feature: `analysis-page-craft` · Epic: `03-broken-page-detection` · Size: M · Depends on: `02-server-page-check/03-assistant-drives-renderer`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `packages/ui/src/page/part-data.tsx` (`field-not-returned` for kit parts), `packages/ui/src/page/bridge.ts` (`useCalculation`), `apps/web/src/artifact-frame/messages.ts` (names leave the frame only when the source quotes them)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md`, the 2026-11-27 line (fields named only when quoted in the source)

## Requirement

`useCalculation` reports when the page reads, from `rows` or `row`, a field that the calculation's result does not have, whatever markup draws it. The check fails with `field-not-returned`, naming the calculation and the fields, under the same rule as today: a name leaves the frame only when the page source writes it as quoted text or as a property access.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A page that draws `rows.map(r => r.totl)` in its own SVG, where the calculation returns `total`, fails the check with `field-not-returned` naming `totl`.
2. A page that reads only returned fields reports nothing.
3. Reading a field of a result with no rows reports nothing (there is no row to read).
4. A name computed at run time from a row value is dropped, as today.
5. Kit parts keep reporting as before.

## Constraints

- No change to what `useCalculation` returns to a page; reading stays as cheap as a property access for the fields that exist.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Checking that the field is the right one for the chart.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
