# Ticket 02 · The original send-out expression

Feature: `hfs-upgrade-and-view-failures` · Epic: `01-hfs-upgrade` · Size: S · Depends on: `01-hfs-upgrade/01-bump-hfs-pin`

## Read first

- `AGENTS.md` (rules 2, 13)
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade-and-view-failures/brief.md` (the probe table: HFS 0.2.8 on PostgreSQL answers 200 to the original expression)
- `packages/fhir-load/README.md` (`views <file>`, "Run a query over the views")
- `packages/fhir-load/src/views.ts` (the `test_catalog` view, `is_send_out`, lines 85-95, and the helper it uses near line 27), `packages/fhir-load/src/seedViews.test.ts`
- `infra/compose/seed/views.json` (generated; `test_catalog` near line 259)
- `git show b1d16f1` (the workaround this ticket retires)

## Requirement

The `is_send_out` column of the `test_catalog` view is defined with the expression it had before commit b1d16f1:

```
iif(extension.where(url = 'http://titration.helios/ext/send-out').valueBoolean, 'Yes', 'No')
```

in the package and in the committed seed Bundle, which is regenerated from the package, not edited by hand.

## Acceptance

1. `infra/compose/seed/views.json` holds exactly that path for `test_catalog.is_send_out`, and no `valueBoolean = true` anywhere.
2. The Bundle equals what the package generates (`pnpm --filter @titration/fhir-load views ../../infra/compose/seed/views.json` leaves no diff).
3. No comment in `packages/fhir-load/src/views.ts` still explains the workaround or names HFS 0.2.5's runner.
4. On the running stack, a `$sql-run` over `test_catalog` answers 200 and every `is_send_out` value is `Yes` or `No`.

## Constraints

- If the helper that built the `= true` form has no other caller after the change, remove it; if it has, leave it as it is.
- No other view changes. `service_line` keeps its expression.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The seed script (ticket 03).
- Any change to the sample data or to other views.

## Definition of done

- `pnpm --filter @titration/fhir-load check` and `pnpm --filter @titration/fhir-load test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
