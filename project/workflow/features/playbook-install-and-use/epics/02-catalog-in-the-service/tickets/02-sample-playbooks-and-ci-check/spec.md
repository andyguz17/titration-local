# Ticket 02 · The two sample playbooks and the check every playbook passes

Feature: `playbook-install-and-use` · Epic: `02-catalog-in-the-service` · Size: M · Depends on: `02-catalog-in-the-service/01-format-reader-and-sources`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` ("Contracts fixed here": A playbook folder, Samples; decisions 4, 5, 6, 8)
- `AGENTS.md` (rules 2, 8, 9, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `.agents/skills/playbook-authoring/SKILL.md` and `template/`: follow it strictly; the two samples are written exactly as it says
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the write door: point 5 and the calculation rules), `docs/decisions/0037-views-made-by-the-assistant.md`, `docs/decisions/0032-generic-views-no-single-analysis.md`
- `services/titration/Titration.Application/Analyses/WritePage/PageDoor.cs`, `PageProblems.cs` (the page checks)
- `services/titration/Titration.Application/Analyses/CreateView/ViewDefinitionDraft.cs`, `ViewRejections.cs` (the view door's definition rules)
- `services/titration/Titration.Application/Analyses/WriteCalculation/CalculationFields.cs`, `CalculationReview.cs`, `SqlCalculationCheck.cs` and `Titration.Application/Code/ICodeViewCatalog.cs` (the calculation checks and the views a query is prepared against)
- `services/titration/Titration.Tests/Code/CodeToolsEnvironment.cs` and `services/titration/prepare_runtime_tests.py` (the code tools a test uses; Biome included)
- `services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs` (the fixture `LoadedHfs`: a disposable HFS holding the sample of `packages/fhir-load`)
- `packages/fhir-load/src/data.ts` (which resource types the local sample data holds; `DiagnosticReport` at lines 325-336) and `packages/fhir-load/README.md`
- `services/titration/Titration.Application/Analyses/GetDataShape/DataShapeReader.cs` (what "holds data" means: a count above 0)
- The playbook reader and its rules written by ticket 01 (`Titration.Application/Playbooks`, `Titration.Tests/Playbooks`)

## Requirement

Two sample playbooks exist under `services/titration/playbooks-samples/`, written by following `.agents/skills/playbook-authoring` to the letter. They are examples for local development and tests: no release carries them (ticket 01), and their names and summaries say they are examples. Neither makes a clinical claim: no threshold, no judgement of good or bad, no recommendation; they count and list.

**`example-lab-reports-by-status`** (the reference example; every requirement is met on the local sample data):

- `name` `Example: lab reports by status`, `version` `1.0.0`, `topic` `Examples`, `madeBy` `An example for local development`; `summary` starts with `Example playbook.`; `whenToUse` is one line for the Assistant; two or three `questions` about how many laboratory reports there are in each status.
- One analysis, `reports-by-status`, titled `Example: lab reports by status`: `page.jsx` with one calculation in SQL, `reports_by_status` (`calculations.json` and `calculations/reports_by_status.sql`), that counts reports by status, read from the playbook's view.
- One view, `views/example_lab_reports_by_status_reports.json`: a ViewDefinition over `DiagnosticReport` with the columns the calculation reads (`id`, `status`), each column with a type and a description, no filter (ADR 0032's column naming).
- One requirement: `label` `Laboratory reports with their status`, a `neededFor` sentence saying the playbook counts reports by status, and a `dataRequirement` of `type` `DiagnosticReport`, `mustSupport` `["status", "issued"]`, `codeFilter` `[{ "searchParam": "status", "code": [{ "code": "final" }] }]`.
- `guide.md` and `working-notes.md` with every section the skill asks for, short, written for this example.

**`example-missing-data`** (minimal; its one requirement is not met on the local sample data):

- `name` `Example: missing data`, `version` `1.0.0`, `topic` `Examples`, `madeBy` `An example for local development`; `summary` starts with `Example playbook.` and says it exists to show a playbook whose data is not there.
- One analysis, `devices-by-status`, titled `Example: devices by status`, with one SQL calculation, `devices_by_status`, over one view, `views/example_missing_data_devices.json`, a ViewDefinition over `Device` (`id`, `status`).
- Exactly one requirement: `label` `Devices`, a `neededFor` sentence, `dataRequirement` of `type` `Device`, `mustSupport` `["status"]`, no `codeFilter`.

An automated test, part of the titration suite (so it runs in CI with `pnpm --filter @titration/titration test`), takes every playbook of both folders (`services/titration/playbooks/` and `services/titration/playbooks-samples/`) and fails, naming the playbook, the file and the problem, when one of them:

- breaks a rule of the format reader of ticket 01;
- has a page that the page door of ADR 0035 would refuse (the same check `PUT /analyses/{id}/page` applies);
- has a calculation that the calculation door would refuse (the same checks `PUT /analyses/{id}/calculations/{name}` applies: name, language, parameters, reads, one read query, the query prepared against the views, declared parameters, the code readable by the formatter);
- has a view whose definition the view door of ADR 0037 would refuse as `invalid-definition`.

## Acceptance

Tests live in `services/titration/Titration.Tests/Playbooks/` (namespace `Titration.Tests.Playbooks`); the quoted text is the test's name.

1. `PlaybookContentTests`, "Every_native_and_sample_playbook_follows_the_format": every folder under the two playbook folders is read by ticket 01's reader with no rule broken; the test fails when the samples folder gives fewer than the two samples named above.
2. `PlaybookContentTests`, "Every_page_of_every_playbook_passes_the_page_door": each analysis page gives an empty list of problems through the page door.
3. `PlaybookContentTests`, "Every_calculation_of_every_playbook_passes_the_calculation_door": each calculation gives an empty list of problems; the views its SQL is prepared against are the ViewDefinitions in the same playbook's `views/` folder, with their declared columns.
4. `PlaybookContentTests`, "Every_view_of_every_playbook_is_a_definition_the_view_door_accepts": each file under `views/` breaks none of the rules the view door answers `invalid-definition` for.
5. `PlaybookContentTests`, "A_page_or_calculation_the_door_refuses_fails_the_check_naming_the_playbook_and_the_file": given a copy of a sample in a temporary folder with a page importing something outside the page scope, and another with a calculation that is not one read query, the same check reports each with the playbook id, the file and the door's sentence.
6. `PlaybookContentTests`, "The_samples_say_they_are_examples": both samples' `name` starts with `Example: `, `summary` starts with `Example playbook.`, and the two names in ordinal order are `Example: lab reports by status`, `Example: missing data`.
7. `SamplePlaybooksDataTests` (uses `LoadedHfs`), "The_sample_data_holds_what_the_reference_example_needs_and_not_what_the_missing_data_example_needs": against the disposable HFS with the `packages/fhir-load` sample, for Organization `northgate-health`, the count of every resource type named in `example-lab-reports-by-status/requirements.json` is above 0, and the count of the type named in `example-missing-data/requirements.json` succeeds with 0.
8. The folder `services/titration/playbooks-samples/` holds exactly the two playbook folders and nothing else.

## Constraints

- (analyst) Names, version, topic, `madeBy`, analysis names, view names, labels and the requirement of each sample are the ones written above; the remaining wording (summaries after the fixed start, questions, `whenToUse`, `neededFor`, Guide, working notes) is the implementer's, in plain English, with the vocabulary of AGENTS.md rule 9 (Assistant, Conversation, Organization; never "chat", "tenant", "mapping", "import", "sync").
- (analyst) Resource types: `DiagnosticReport` is the type the local sample data holds for the reference example and `Device` the one it does not hold. Acceptance 7 is the proof. If that test shows `Device` holds resources or HFS refuses it, use the first of `SupplyDelivery`, `ImagingStudy`, `Immunization` for which the test passes, rename the analysis, the view and the label to match, and say so in the report. If it shows `DiagnosticReport` holds none, stop and report: the brief expects it.
- A playbook's SQL calculations read only the views in that playbook's own `views/` folder (the authoring skill's rule); a calculation that names any other view fails the check ("There is no view named …"), because Install makes only the playbook's views.
- (analyst) Of the view door's rules, the check applies the ones that need no data (`invalid-definition`, `Titration.Application/Analyses/CreateView/ViewDefinitionDraft.cs`). `no-data`, `not-answerable` and `name-taken` need an Organization's HFS and are met at Install, not here.
- (analyst) "Passes the door" means the door's list of problems is empty. The check does not require a file to be laid out as the door's formatter would lay it out, and it stores nothing.
- The check uses the door's own code (`PageDoor`, `CalculationFields`, `CalculationReview`, `ViewDefinitionDraft`), not a copy of its rules, with the code tools environment the other door tests use. A missing code tools environment fails the test; it never skips.
- The check does not fail when a playbook's content changes without a version bump: that is not required in this feature.
- File names inside `analyses/<name>/` are the ones the authoring skill fixes: `page.jsx`, `calculations.json`, `calculations/<calculation name>.sql`. If the skill and the reader of ticket 01 disagree, stop and report.
- The samples contain no patient data, no name, no identifier: files of definitions only.
- No Organization data is read or stored by this ticket other than counts in acceptance 7, so there is no Organization scoping to test here.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any playbook under `services/titration/playbooks/` (it stays with its `README.md` only).
- Report pieces in a sample (`report-artifact`).
- Checking requirements through the checker (ticket 03) and the endpoints (ticket 04).
- A version-bump check; a content hash.
- Changing the door's rules, the format or the skill.
- Loading the samples anywhere other than through `Playbooks:SamplesPath` (ticket 01).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- `services/titration/README.md` (its Playbooks section) names the samples folder, the two samples and the test that every playbook must pass.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched and the resource types acceptance 7 proved.
