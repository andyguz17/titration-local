# Ticket 03 · The seed checks that every view answers

Feature: `hfs-upgrade-and-view-failures` · Epic: `01-hfs-upgrade` · Size: S · Depends on: `01-hfs-upgrade/02-retire-send-out-workaround`

## Read first

- `AGENTS.md` (rules 2, 12, 13)
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade-and-view-failures/brief.md` (Understanding)
- `infra/compose/seed/load.sh` (whole file: `say`, `fail`, `call`, `flat_body`, the numbered steps), `infra/compose/seed/views.json`
- `infra/compose/README.md` (the seed step), `infra/compose/compose.yaml` (the `seed` service: its image and what it mounts)
- `packages/fhir-load/README.md`, "Run a query over the views" (the `$sql-run` request)

## Requirement

Today the seed only checks that publishing the views Bundle answers 200, so v0.1.4 deployed green with a view HFS could not run. After the load is complete, the seed asks HFS for the row count of every view in the views file (`select count(*) as n from <name>` through `$sql-run`, the view as the only dependency) and fails on the first one that does not answer 200.

The views are every `ViewDefinition` and every `sql-view` `Library` of `SEED_VIEWS_FILE`, by `name`, in file order.

The check can also run alone: `load.sh --check-views` does only this step against `HFS_URL` and exits.

## Acceptance

1. A full seed run ends, after the Patient count, with the line `seed: views answer: N of N` (N is the number of views in the file) before its final `done` line.
2. A view that does not answer 200 stops the seed with `seed: FAILED view <name>: observed <status>, expected 200` and exit code 1; later views are not asked.
3. `sh infra/compose/seed/load.sh --check-views` with `HFS_URL` set runs only the check: it publishes nothing and submits nothing, prints `seed: views answer: N of N` and exits 0, or fails as in 2.
4. `infra/compose/README.md` says, where it describes the seed, that it ends by asking every view for its rows and names the `--check-views` form.

## Constraints

- The script keeps its contract: `sh` and `curl` plus the tools the `seed` service's image already has; no new image, package or language. If the SQL must be base64-encoded and the image has no `base64`, state in the report how the request is built instead.
- Use the script's own `call`, `say` and `fail`; the failure line has the existing shape `FAILED <step>: observed <x>, expected <y>` with the step `view <name>`.
- Honour `SEED_TIMEOUT_MINUTES` the way the other steps do. Log no row values, only the count of views.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A CI job that starts the Compose stack.
- Checking column values or row counts against expected numbers.

## Definition of done

- `sh -n infra/compose/seed/load.sh` is clean.
- The check was run against a running HFS with the committed views file (output in the report).
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
