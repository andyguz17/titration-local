# Ticket 02 · The fhir-load development CLI

Feature: `analysis-runs` · Epic: `01-hfs-and-views` · Size: M · Depends on: `01-hfs-and-views/01-hfs-in-aspire`

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (Scope, S1, S7; the Northgate sample)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decision 2
- `AGENTS.md` (rules 1, 5, 7, 8, 12, 15)
- `.agents/skills/repo-hygiene/SKILL.md` (adding a workspace; `packages/*` is already a workspace glob; no new root folder)
- `services/titration/Titration.Infrastructure/Database/Migrations/005_northgate_sample.sql`: the seven view names, their columns and meanings (lines 13 to 61) and the sample rows; the TPAD block code (what the views must answer)
- `F:/Helios/hfs/crates/rest/README.md` (transaction Bundles on `POST /`, tenancy header `X-Tenant-ID`, SQL-on-FHIR: ViewDefinition resources, `sql-view` and `sql-query` Libraries, `$sql-run`), `F:/Helios/hfs/crates/rest/src/handlers/sof/run.rs` (parameter table in the doc comment), `F:/Helios/hfs/crates/rest/tests/sof_sqlquery.rs` (Library shapes)
- `packages/ui/package.json` and `apps/web/package.json` (TypeScript versions, scripts shape, vitest)

## Requirement

A development-only workspace `packages/fhir-load` (`@titration/fhir-load`, TypeScript, Node, no React) with a README whose first line says it is a development tool, never part of the product or the deployment, and two commands:

- `pnpm --filter @titration/fhir-load generate --out <dir>` writes two transaction Bundles, deterministic (seeded pseudo-random, byte-identical on every run): `01-views.json` with the seven TPAD views and `02-northgate-tpad.json` with the Northgate data. The output folder is git-ignored.
- `pnpm --filter @titration/fhir-load load <dir or file> --url <HFS base URL> --organization <id>` posts each Bundle (files in name order) to `POST /` with `X-Tenant-ID: <organization>`, prints one line per bundle with the number of entries accepted, ends with `Loaded`, exits non-zero with HFS's OperationOutcome text on failure. Loading is idempotent: every entry uses `PUT` with a fixed id (or conditional update on a fixed identifier), and running `load` twice leaves one copy of everything and prints that the bundle was already loaded (compare counts before and after, or check a marker resource).

The views (`01-views.json`), named exactly as the seed names them, each with a `name`, a `url` under `http://titration.helios/views/<name>` and column descriptions equal to the seed's "meaning" texts:

- `encounters`, `lab_orders`, `lab_results`, `lab_reports`, `test_catalog`, `providers`: ViewDefinition resources over Encounter, ServiceRequest, Observation, DiagnosticReport, ActivityDefinition and Practitioner, with the seed's columns and types.
- `v_pending_at_discharge`: a `sql-view` Library (SQL in `content`, `depends-on` artifacts naming the views it joins) that yields the seed's nine columns, one row per lab order still pending at discharge (ordered before discharge, no final result before discharge; `resulted_ts` and `hours_to_result` null when never resulted). If HFS cannot expose a `sql-view` Library to `$sql-run` as a dependency, record it in the README and in the report, and instead emit the view as a ViewDefinition over ServiceRequest with the pending logic the adapter (ticket 03) can complete; do not silently change the column set.

The data (`02-northgate-tpad.json`), fictional and pseudonymous only (rule 12): the Organization Northgate Health; Practitioners with ids `PR-0001`… and names that are pseudonyms (`Provider PR-0417`), specialties and service lines; a test catalog of about 60 LOINC-coded ActivityDefinitions with a send-out flag; about 2,000 Encounters discharged between 2026-07-01 and 2026-09-30 across the seven service lines of the seed with inpatient or observation class; lab ServiceRequests per encounter, of which a realistic share (roughly one in five encounters) have at least one order still pending at discharge, so that `v_pending_at_discharge` yields between 2,500 and 5,000 rows and the weekly counts vary; Observations and DiagnosticReports for resulted orders with `effective` and `issued` times; every date in `America/Chicago`. No names, addresses, identifiers or free text that could be real. Patients are referenced by pseudonymous ids (`pat-000123`) with the minimum fields a Bundle needs.

## Acceptance

1. Given an empty HFS, when `generate` then `load` run, then `load` prints seven view resources accepted in the first bundle and the entry count of the second, ends with `Loaded`, and `GET {url}/ViewDefinition?_count=50` with the Organization header returns at least six ViewDefinitions whose names are the six base views.
2. Given the loaded HFS, when `$sql-run` is called with a `sql-query` Library `select count(*) as n from v_pending_at_discharge` (built as the README of the package documents), then `n` is between 2,500 and 5,000.
3. Given `generate` run twice into two folders, then the files are byte-identical.
4. Given `load` run a second time, then it prints that the bundles were already loaded and the counts in HFS do not change.
5. Given a wrong URL, then `load` exits non-zero with a one-line reason.

## Constraints

- Dev-only: not referenced from `apphost`, from any service or from the product; no workspace depends on it. The root `README.md` list of folders does not change (it lives under `packages/`).
- Generated output is never committed (rule 5): `.gitignore` entry for the out folder.
- The package passes `pnpm check` (tsc) and `pnpm test` (a vitest test for determinism and for the pending logic on a tiny in-memory sample) so the root gates stay green (rule 15).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report. A FHIR typing library is acceptable only if stated.

## Out of scope

- Listing or querying views from the service (ticket 03).
- Anything in the product that loads data.
- Synthea or other external datasets.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/fhir-load check` and `pnpm --filter @titration/fhir-load test` are green; `pnpm check` at the root still passes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No protected health information, no secrets.
- Nothing committed; the report lists the files touched.
