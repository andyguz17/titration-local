# Ticket 02 · fhir-load loads the sample through an HIE source

Feature: `loads-through-hie` · Epic: `02-local-loads` · Size: M · Depends on: `02-local-loads/01-samples-folder`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/brief.md`
- `packages/fhir-load/README.md`, `packages/fhir-load/src/cli.ts`, `generate.ts`, `load.ts`, `bundle.ts`, `load.test.ts`
- `apps/web/src/stores/folder-source.ts` and `apps/web/src/services/hie/types.ts` (what New source sends to `POST /api/sources`, the source read's `records` and `freshness`)
- `apps/web/README.md`, the Sources section (HIE's own `fhir_passthrough` reads "None needed")
- `docs/decisions/0027-ingestion-in-hie-files-only.md`

## Requirement

`@titration/fhir-load` no longer writes to HFS. `generate --out <folder>` writes the Northgate sample as FHIR NDJSON, one file per resource type, and no views. `load [--hie <url>] [--folder <host folder>] [--path <folder as the engine sees it>]` writes those files to the folder (default `apphost/hie/samples/northgate` of the checkout, seen by the engine as `/samples/northgate`), creates in HIE (default `http://localhost:5171`) the folder source `northgate-sample`, named "Northgate sample", NDJSON, with no transform and no expected arrival, and waits until the engine reports every record sent. A second run changes nothing and says so.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given an empty stack, when `load` runs, then it prints one progress line while it waits, ends with a line starting `Loaded` that carries the number of resources (32452) and the source id, and exits 0; HFS then holds Patient 1711, Encounter 2000, ServiceRequest 8883, Specimen 8472, Observation 8472, DiagnosticReport 2671, Organization 3, Practitioner 120, PractitionerRole 120, and no ViewDefinition and no Library.
2. Given the sample loaded, when `load` runs again, then it prints `already loaded`, exits 0, and the source's `sent` and HFS's counts are unchanged.
3. Given the engine unreachable, or refusing the source, or reporting rejected records or an unreadable file, then `load` prints one line with the engine's reason and exits non-zero.
4. The source in `GET /api/sources/northgate-sample` has format `ndjson`, no `expect_every`, a `freshness` that is not `late`, and a transform the Sources page reads as "None needed".
5. `load --url ...` and `load --organization ...` are refused with the usage line; the usage names `generate` and `load` and no option that addresses HFS.
6. `generate --out <folder>` twice writes byte-identical files, one `<n>-<ResourceType>.ndjson` per type, every line one resource.

## Constraints

- The package never calls HFS: no HFS URL, no `X-Tenant-ID`. What it knows of HIE's API is what the web sends (same body, same passthrough the web uses for "None"); if the engine's own passthrough needs a file prepared by titration, say so in the report before adding a titration call.
- The 34 view definitions and the `views` command are not touched here (ticket `03-deploy-seed/02-views-leave-the-seed`); `load` and `generate` simply stop writing views.
- No runtime dependency is added (the package runs on Node's type stripping); tests need no network.
- `packages/fhir-load/README.md` and `packages/README.md` describe the new commands; the README's line about running under Aspire is false today and goes (rule 13).
- Vocabulary: a source receives; never "import" or "sync" (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Other documents and the titration tests that call `load` (ticket 03).
- A way to remove the source or its data.
- CSV or a transform.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/fhir-load check` and `pnpm --filter @titration/fhir-load test` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
