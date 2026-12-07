# Ticket 03 · Check a playbook's requirements against the Organization's data

Feature: `playbook-install-and-use` · Epic: `02-catalog-in-the-service` · Size: M · Depends on: `02-catalog-in-the-service/01-format-reader-and-sources`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` (decisions 6 and 7; "Contracts fixed here": A playbook folder `requirements.json`, Logs; Out: the check inside HFS, titration#463 and hfs#3014, is not to be built)
- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `.agents/skills/playbook-authoring/SKILL.md` (how a requirement is declared)
- `services/titration/Titration.Application/Analyses/GetDataShape/DataShapeKeeper.cs` (how an answer is kept: the minutes, the receipt check, what is not kept) and `Titration.Application/Analyses/IDataReceipts.cs`
- `services/titration/Titration.Application/Analyses/GetResourceShape/ResourceShapeReader.cs`, `ResourceShapeBuilder.cs`, `ResourceShapeDto.cs`, `ResourceShapeKeeper.cs` (the populated elements of a resource type: element paths are dotted, without array indexes, and only primitives and Codings appear)
- `services/titration/Titration.Application/Analyses/Data/IAnalysisDataSource.cs`, `DataResult.cs`, `DataFailures.cs`, `OrganizationData.cs`
- `services/titration/Titration.Infrastructure/Hfs/HfsAnalysisDataSource.cs` (`CountResources`, lines 170-174: today a refused count reads as 0) and `HfsCalls.cs` (the Organization as `X-Tenant-ID`, one log line per call)
- `services/titration/Titration.Application/Analyses/AnalysesOptions.cs` (`DataProfileMinutes`, `ShapeSampleSize`)
- `services/titration/Titration.Tests/Analyses/DataShapeTests.cs`, `ResourceShapeTests.cs`, `FakeDataReceipts.cs`, `InMemoryDataSource.cs`, `Titration.Tests/Hfs/HfsAnalysisDataSourceTests.cs`, `Titration.Tests/Observability/CapturingLoggerProvider.cs`
- The playbook model of ticket 01 (`Titration.Application/Playbooks`): the requirement and its `DataRequirement`

## Requirement

One interface, `IRequirementsChecker` in the application layer, answers for an Organization and the requirements of one playbook the state of each requirement, in the order given: `available`, `missing` or `unchecked`. It takes a `fresh` flag. It is the only place that decides whether a requirement is met; the catalog (ticket 04) and Install (epic 03) ask it and nothing else. An implementation that asks HFS for the exact check (titration#463) could replace this one later without changing a caller.

The implementation of this ticket checks with what HFS 0.2.10 has (decision 6):

1. **Count.** It counts the Organization's resources of `dataRequirement.type` with every `codeFilter` as a FHIR search parameter. No matching resource: `missing`.
2. **Elements.** With at least one match, it reads the populated elements of that resource type (the resource shape) and looks for every `mustSupport` path. Every one populated: `available`. One not populated: `missing`. A requirement without `mustSupport` is `available` after step 1.
3. **Cannot tell.** When HFS cannot be reached, times out, answers an error or refuses the request, at either step: `unchecked`. Never `missing`, and never an exception to the caller.

`dateFilter` is never read: a requirement with one gets the answer it would get without it.

Answers are kept the way the data shape is kept: per Organization and per requirement for `Analyses:DataProfileMinutes` (15 by default), answered at once meanwhile, checked again when the engine received data after the answer was kept, and checked again when asked with `fresh`. An `unchecked` answer is never kept.

Every check that reaches HFS writes one structured Information line: the Organization, the resource type, the number of code filters and of `mustSupport` paths, the outcome, for `missing` the reason (`no-match` or `element-not-populated`) and the duration. An `unchecked` outcome is a Warning with the failure kind. Nothing read from a resource, no label and no code value is in the line.

## Acceptance

Each statement is covered by a test in `services/titration/Titration.Tests/Playbooks/RequirementsCheckerTests.cs` (namespace `Titration.Tests.Playbooks`) whose name is the quoted text, except 11.

1. "A_requirement_with_a_matching_resource_and_every_element_populated_is_available".
2. "No_matching_resource_is_missing": the count is 0; the resource shape is not read.
3. "An_element_that_is_not_populated_is_missing": the count is above 0 and one `mustSupport` path is in no sampled resource.
4. "A_must_support_path_is_populated_when_it_or_anything_below_it_is": with only `code.coding` and `code.text` populated, `mustSupport` `["code"]` is `available`; `["codeX"]` is `missing` (a path is matched whole or as a parent followed by `.`, never as a prefix of a name).
5. "The_code_filters_go_to_the_count_as_search_parameters": a requirement of type `DiagnosticReport` with code filters `status` = [`final`, `amended`] and `category` = [system `http://terminology.hl7.org/CodeSystem/v2-0074`, code `LAB`] counts with `status=final,amended` and `category=http://terminology.hl7.org/CodeSystem/v2-0074|LAB`, both in one search.
6. "A_date_filter_never_changes_the_answer".
7. "A_data_source_that_fails_or_refuses_gives_unchecked_never_missing": a theory over unreachable, timed out, server error and refused, at the count and at the shape; each gives `unchecked` and nothing is thrown.
8. "An_answer_is_kept_for_the_configured_minutes_and_an_unchecked_one_is_not": inside the minutes the data source is not asked again for `available` and `missing`; after them it is; after `unchecked` the next question asks again at once. Time comes from the test's `TimeProvider`, never from the clock of the machine.
9. "Data_received_after_the_answer_was_kept_checks_again" and "Fresh_checks_again": in both the data source is asked again inside the minutes, count and shape.
10. "One_Organization_never_gets_the_answer_kept_for_another": two Organizations with the same requirement and different data get different answers, in both orders of asking, and every call to the data source carries the Organization asked for.
11. `Titration.Tests/Hfs/HfsAnalysisDataSourceTests.cs`, "A_count_with_search_parameters_asks_HFS_with_them_escaped_and_a_refusal_is_a_failure": for the requirement of acceptance 5, HFS receives exactly `DiagnosticReport?status=final,amended&category=http%3A%2F%2Fterminology.hl7.org%2FCodeSystem%2Fv2-0074|LAB&_summary=count` under the Organization's `X-Tenant-ID`; a 400 from HFS is a failure for this count, not 0.
12. "Each_check_logs_the_Organization_the_type_and_the_outcome_and_nothing_of_the_data": one line per check that reached HFS with the fields above; no line contains the label, a code value or a resource id used by the test; a kept answer writes no line.
13. "Several_requirements_are_answered_in_the_order_given": three requirements with three different states come back in that order.

## Constraints

- (analyst) Search parameters: each `codeFilter` becomes `<searchParam>=<values>`; the values of its `code` list are joined with `,` (FHIR "or"); a Coding with a `system` is `system|code`, one without is `code`; several code filters are separate parameters of the same search (FHIR "and"). The parameter name, each system and each code are percent-escaped on their own; the `,` and `|` that join them are written as they are, so a `,` inside a code can never read as a second value.
- (analyst) A `mustSupport` path is populated when the resource shape lists, with at least one sampled resource, an element or a coded element whose path is that path or starts with that path followed by `.`. A path the shape can never list (a misspelt element, a FHIRPath function) is simply not populated: `missing`.
- (analyst) A count that HFS refuses (a 4xx) is `unchecked`: a refusal is not evidence that the data is absent. The existing unfiltered count, where a refused type reads as 0, keeps its behaviour for its present callers; the checker does not rely on it.
- (analyst) The kept answers use the existing setting `Analyses:DataProfileMinutes`; no new setting. `available` and `missing` are kept; `unchecked` is not. A requirement is identified by its `type`, `mustSupport` and `codeFilter`, never by its label, so two playbooks with the same requirement share the answer.
- (analyst) With `fresh`, nothing kept is used: the count and the resource shape are both read from HFS again, and what they answer replaces what was kept.
- The elements come from the same reading that `GET /analyses/data/shape/{resourceType}` uses (the most recently updated `Analyses:ShapeSampleSize` resources of the type, not narrowed by the code filters): no second way of working out a shape.
- Every read is for the Organization of the call; nothing kept is shared between Organizations (acceptance 10).
- The interface is in the application layer and names no HFS type; HFS is reached only through `IAnalysisDataSource`.
- No change in HFS, no new HFS operation; titration#463 and hfs#3014 are not touched.
- No coverage threshold, no share of resources: one matching resource and populated elements are enough.
- Vocabulary of AGENTS.md rule 9: Organization, never "tenant" (the header name `X-Tenant-ID` is HFS's and stays inside the HFS adapter).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any endpoint (ticket 04) and the state of a whole playbook (ticket 04).
- Refusing an install (epic 03).
- A check against views or the view profile.
- Checking `dateFilter`, value sets, profiles or any other field of a DataRequirement.
- Changing `GET /analyses/data/shape` or its keepers' behaviour for their present callers.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- `services/titration/README.md` (its Playbooks section) says how a requirement is checked, the three answers, how long an answer is kept and the log line.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
