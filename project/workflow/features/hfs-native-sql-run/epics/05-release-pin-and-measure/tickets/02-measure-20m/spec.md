# Ticket 02 · Measure on 19 million resources and set the calculation limit

Feature: `hfs-native-sql-run` · Epic: `05-release-pin-and-measure` · Size: M · Depends on: `05-release-pin-and-measure/01-pin-hfs-release`, `02-long-calculations-and-views/01-calculation-deadline`

## Read first

- `AGENTS.md` (rules 1, 2, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md` (decisions 3 and 4, and "Notes for the orchestrator")
- `infra/compose/README.md`: "HFS limits" (lines 59-116, the existing measurement on TPAD v5 and how the limits follow from it) and the seed (lines 122-136: the `SEED_*` variables, the TPAD v6 example)
- `infra/compose/.env.example`, `infra/compose/seed/load.sh`, `infra/compose/compose.yaml` (services `hfs`, `seed`, `titration`)
- The corpus: `https://hfs-manual-test.s3.us-east-1.amazonaws.com/manifest.json` (a Bulk Data manifest whose 24 `output` URLs point at NDJSON files in the public bucket `hfs-manual-test`, region `us-east-1`); described in HFS's `MANUAL_TESTING_MATRIX.md` (`gh api repos/HeliosSoftware/hfs/contents/MANUAL_TESTING_MATRIX.md --jq .content | base64 -d | sed -n 95,130p`): Synthea R4, 18,955,865 resources, 11,704 patients, 7,699,987 Observations
- The measurement of the previous upgrade as a model: `git log --oneline -3 -- infra/compose/README.md`

## Requirement

The Compose stack of this feature is up on the released HFS with the corpus loaded (the orchestrator starts it and runs the seed; this ticket makes that possible and then measures).

1. **The seed can load the corpus.** Setting the `SEED_*` variables to the corpus loads it through the HIE source, as TPAD v6 is loaded today, and the seed ends with `seed: done` after checking the counts against the manifest. If the seed or the HIE source cannot read that bucket's layout as it is, change what is needed for it; TPAD v5 stays the default and keeps working. `infra/compose/README.md` gains the corpus as a second example beside TPAD v6, with its variables.
2. **Measure**, through the web address of the stack, one request at a time, three passes, keeping the slowest, with views made through titration (`POST /api/titration/analyses/views`), one per resource type among the five largest of the corpus, each with the columns the generic views of `packages/fhir-load` give that type:
   - making a view on the largest type, from request to answer;
   - sample rows and facts of each view;
   - through a SQL calculation: 1, 50 and 500 rows of the largest view, plain (`select * ... limit n`) and with a filter that few rows meet;
   - a grouped count over the largest view (`select <a code column>, count(*) ... group by 1`);
   - a join of the two largest views on the patient with a grouped count;
   - a full data profile pass (from the log line `analysis.data_profile ... in <ms> ms`);
   - how long the load and HFS's indexing took, and the size of the database volume.
3. **An abandoned read.** Start the join through an interactive read that titration cuts at its limit (the sample of a view that is slow, or `hfs_run_sql`), and observe in PostgreSQL (`pg_stat_activity`) whether HFS's statement stops when the caller goes away or runs on to HFS's limit. Record what happens. If it runs on, open an issue in `HeliosSoftware/titration` that describes it with the numbers and names it as a request for the HFS team; do not work around it.
4. **Set the calculation limit.** Rule: HFS's three limits are three times the slowest measured calculation (the grouped count or the join), rounded up to the next full minute, and never below 120 seconds; `Hfs:CalculationTimeoutSeconds` is 5 seconds above. Apply the rule's result in the Compose stack and the apphost (replacing the 600 and 605 of ticket `02-long-calculations-and-views/01`), and in every README that states them.
5. **Write it down** in `infra/compose/README.md` under "HFS limits": the date, the HFS version, the corpus, the table of measured times (one row per read above), the load figures, the outcome of point 3, the rule and the limits that follow. The TPAD v5 table stays as the record of the earlier version.

## Acceptance

1. With the documented variables the seed loads the corpus and ends `seed: done`; HFS holds 18,955,865 resources or more, 11,704 patients.
2. `infra/compose/README.md` has the table with a time for every read listed in point 2, dated, with the HFS version and the corpus named.
3. The limits in `infra/compose/compose.yaml` and `apphost/apphost.cs` are the ones the rule gives for the table's numbers, and the README's limits table says the same.
4. Every calculation of the table finishes under the configured calculation limit when repeated.
5. The README states what happens to a statement whose caller went away, and names the issue if one was opened.
6. The default dataset of the seed is still TPAD v5.

## Constraints

- Measure on the Compose stack (PostgreSQL), never on Aspire; write the numbers as measured, with no rounding in favour and no estimate presented as a measurement. A read that fails or runs out of time is a row of the table that says so.
- No patient data in the README, the logs or the issue: counts and times only (rule 12).
- The views of the measurement are made through titration, not written into HFS directly, and the README lists their names and resource types so the measurement can be repeated.
- If the slowest calculation is so slow that the rule gives more than 30 minutes, apply 30 minutes, say so in the README and in the report, and name issue #461 (iterating on a sample) as the follow-up; do not raise the limit further.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Making anything faster: this ticket measures and sets limits.
- Sampling, persisted views, an analytic store (issue #461); the kept data profile (issue #450).
- The hosted deployment and its dataset.

## Definition of done

- The Compose configuration is valid (`docker compose -f infra/compose/compose.yaml config`) and `dotnet build` of `apphost` is green.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green when a limit or an option's default changed.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched, the numbers of the table and the limits chosen.
