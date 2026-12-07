# Ticket 04 · List the playbooks and read one, with their state for the Organization

Feature: `playbook-install-and-use` · Epic: `02-catalog-in-the-service` · Size: M · Depends on: `02-catalog-in-the-service/02-sample-playbooks-and-ci-check`, `02-catalog-in-the-service/03-requirements-checker`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` ("Contracts fixed here": Titration endpoints, Logs; decisions 6, 7, 12)
- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` ("Walkthrough and why" point 1: what the catalog and the detail show) and the artboard `docs/design/mockups/conversation-first/project/Playbooks.dc.html` (what a row, a piece line and a requirement line carry; report pieces drawn there are not built)
- `docs/decisions/0015-openapi-contract-titration-web.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md`
- `services/titration/Titration.Api/Tasks/TasksEndpoints.cs`, `Titration.Application/Tasks/ListTasks/`, `Titration.Application/Tasks/GetTask/` (the newest list and detail: a group, one handler per query, the 404)
- `services/titration/Titration.Api/OpenApi/SchemaNames.cs`, `StringEnumSchemaTransformer.cs` and `Titration.Tests/Tasks/TasksOpenApiTests.cs` (schema names without `Dto`, kebab string enums, how the document is asserted)
- `services/titration/Titration.Api/Organizations/RequestOrganizationContext.cs` and `Titration.Api/Errors/` (the Organization of the request; the `{ code, message, correlationId }` error)
- `services/titration/Titration.Tests/Tasks/TaskEndpointTests.cs`, `Titration.Tests/Analyses/NorthgateClient.cs`, `Titration.Tests/Hfs/HfsViewsIntegrationTests.cs` (the fixture `LoadedHfs`)
- The catalog of ticket 01, the samples of ticket 02 and `IRequirementsChecker` of ticket 03 (`Titration.Application/Playbooks`)
- `services/titration/README.md`, section "Contract" (where the OpenAPI document is written and the list of operation ids), and `apps/web/README.md`, line 87 with `apps/web/package.json` script `generate` (how the web's `src/services/titration/openapi.gen.ts` is regenerated from `services/titration/openapi/titration.json`)

## Requirement

Two queries, `ListPlaybooks` and `GetPlaybook`, both for the Organization of the request, exactly as the brief's contracts name their endpoints.

`GET /playbooks` answers 200 with `{ "items": [...] }`: every playbook of the catalog, ordered by `name`, each with `id`, `name`, `topic`, `version`, `madeBy`, `analyses` (how many analyses it holds), `state` and `missingCount`. `?fresh=true` checks the data again instead of answering from what the checker keeps.

`GET /playbooks/{id}` answers 200 with the same fields plus `summary`, `questions` (the texts, in the playbook's order), `pieces`, `requirements` and `installedAt`; 404 for an id the catalog does not hold.

- `pieces`: one item per analysis in the order of `playbook.json`, each `{ "kind": "analysis", "name": <the analysis title>, "line": <the analysis summary> }`, then one last item for the Guide: `{ "kind": "guide", "name": "Guide for the Assistant", "line": <guide.summary> }`.
- `requirements`: one item per requirement in the order of `requirements.json`, each `{ label, neededFor, state }` with `state` `available`, `missing` or `unchecked` as the checker answers it.
- `state` of a playbook: `missing` when at least one requirement is `missing`; otherwise `unchecked` when at least one is `unchecked`; otherwise `ready`. `missingCount` is the number of requirements whose state is `missing`.
- `installed` is a value of `state` and `installedAt` is a field of the detail from this ticket on, so the contract is whole; in this ticket nothing can be installed, so `state` is never `installed` and `installedAt` is always null. `03-install-and-remove/02-install-and-remove` makes them real.

The service never answers an error because the data could not be checked: with HFS down both endpoints answer 200 and the playbooks read `unchecked`.

Both operations are in the OpenAPI document, so the web's generated types include them.

## Acceptance

Tests live in `services/titration/Titration.Tests/Playbooks/` (namespace `Titration.Tests.Playbooks`); the quoted text is the test's name. The hosts of these tests load `services/titration/playbooks-samples` through `Playbooks:SamplesPath`, with a data source of the test standing in for HFS unless said otherwise.

1. `PlaybookCatalogEndpointTests`, "The_list_answers_the_playbooks_by_name_with_their_state_and_missing_count": with data that meets the reference example and not the other, `GET /playbooks` answers 200 and `items` is exactly `example-lab-reports-by-status` (`name` `Example: lab reports by status`, `topic` `Examples`, `version` `1.0.0`, `madeBy` `An example for local development`, `analyses` 1, `state` `ready`, `missingCount` 0) then `example-missing-data` (`state` `missing`, `missingCount` 1), and no item has any other field.
2. `PlaybookCatalogEndpointTests`, "The_order_is_by_name_not_by_id": with a samples folder of the test whose ids and names sort differently, the items come ordered by `name` (ordinal, ignoring case), then by `id`.
3. `PlaybookCatalogEndpointTests`, "A_playbook_whose_data_cannot_be_checked_is_unchecked_and_the_answer_is_still_200": with the data source failing, the list and the detail answer 200, every playbook's `state` is `unchecked`, `missingCount` is 0 and every requirement's `state` is `unchecked`.
4. `PlaybookCatalogEndpointTests`, "A_missing_requirement_wins_over_one_that_could_not_be_checked": a playbook with one requirement `missing` and one `unchecked` has `state` `missing` and `missingCount` 1.
5. `PlaybookCatalogEndpointTests`, "Fresh_checks_the_data_again": after a first `GET /playbooks`, the data changes; a second plain `GET /playbooks` answers the kept state, `GET /playbooks?fresh=true` answers the new one, and a plain one after it answers the new one too. `?fresh=false` is the plain request; `?fresh=maybe` answers 400.
6. `PlaybookCatalogEndpointTests`, "The_detail_answers_the_pieces_and_each_requirement_with_its_state": `GET /playbooks/example-missing-data` answers 200 with the list fields, `summary` (starting `Example playbook.`), `questions` (a non-empty list of texts), `pieces` (one `analysis` piece with the analysis title and summary, then the `guide` piece named `Guide for the Assistant` with `guide.summary`), `requirements` (exactly one, with its `label`, `neededFor` and `state` `missing`) and `installedAt` present and null.
7. `PlaybookCatalogEndpointTests`, "An_unknown_id_is_404_playbook_not_found": `GET /playbooks/no-such-playbook` answers 404 with `code` `playbook-not-found` in the service's error body; so does an id that is not lower kebab-case; the data source is not asked.
8. `PlaybookCatalogEndpointTests`, "Each_Organization_gets_the_state_of_its_own_data": two Organizations configured in the test host, one whose data meets the reference example and one with no data: the first reads it `ready`, the second `missing`, in both orders of asking and with and without `fresh`.
9. `PlaybookCatalogEndpointTests`, "A_request_without_an_Organization_is_refused_as_every_scoped_endpoint_refuses_it": both endpoints answer 400 without `X-Organization-Id`.
10. `PlaybookCatalogEndpointTests`, "Without_SamplesPath_the_list_is_empty": a host without the setting answers 200 `{ "items": [] }` and asks the data source nothing.
11. `PlaybookCatalogEndpointTests`, "Each_read_logs_the_Organization_and_what_was_answered": one Information line per request: for the list, the Organization, how many playbooks, how many in each state, whether fresh, the duration; for the detail, the Organization, the playbook id, its version, its state, the duration. No label, no summary, no question text.
12. `PlaybooksOpenApiTests`, "Document_names_the_catalog_actions_and_their_schemas": `/playbooks` `get` has operation id `ListPlaybooks` and the query parameter `fresh`; `/playbooks/{id}` `get` has `GetPlaybook` and a 404 answer; the schemas `PlaybookList`, `PlaybookSummary`, `Playbook`, `PlaybookPiece` and `PlaybookRequirement` exist with the fields above; the enums are kebab strings: `PlaybookState` = `installed`, `ready`, `missing`, `unchecked`; `RequirementState` = `available`, `missing`, `unchecked`; `PlaybookPieceKind` = `analysis`, `guide`.
13. `SamplePlaybooksOnLoadedDataTests` (uses `LoadedHfs`), "The_reference_example_is_ready_and_the_missing_data_example_is_missing_one_thing": against the disposable HFS with the `packages/fhir-load` sample and the real checker, for `northgate-health`, `GET /playbooks?fresh=true` gives `ready` with `missingCount` 0 for `example-lab-reports-by-status` (every requirement `available` in its detail) and `missing` with `missingCount` 1 for `example-missing-data`.
14. After `pnpm --filter @titration/titration build` and `pnpm --filter @titration/web generate`, `apps/web/src/services/titration/openapi.gen.ts` contains the operations `ListPlaybooks` and `GetPlaybook` and the schemas of acceptance 12, and `pnpm --filter @titration/web check` is green. The file is git-ignored and regenerated by the web's `dev`, `check`, `test` and `build`: nothing of it is committed and nothing in `apps/web` is edited by hand.

## Constraints

- Paths, field names and state values are the brief's, verbatim. No other endpoint: install, remove, `GET /playbooks/installed` and `GET /playbooks/{id}/guide` belong to epics 03 and 05.
- (analyst) The list is wrapped as `{ "items": [...] }`, as the service's other lists are (`GET /analyses/data/shape`, `GET /tasks`).
- (analyst) A piece is `{ kind, name, line }`; the Guide's piece is named `Guide for the Assistant` (the artboard's text) and comes last. `questions` is a list of texts.
- (analyst) State of a playbook from its requirements: `missing` wins over `unchecked`, which wins over `ready`; `missingCount` counts only `missing`.
- (analyst) Order: by `name`, ordinal ignoring case, then by `id`.
- (analyst) The 404 code is `playbook-not-found`, message `Playbook not found`; an id that cannot be a playbook id is the same 404, never a 400.
- (analyst) `fresh` is an optional boolean of the list only; the detail takes no `fresh` and answers from what the checker keeps (checking what is not kept).
- (analyst) Schema names: `PlaybookList`, `PlaybookSummary` (a list item), `Playbook` (the detail), `PlaybookPiece`, `PlaybookRequirement`, `PlaybookState`, `RequirementState`, `PlaybookPieceKind`. Log event names: `playbooks.list` and `playbooks.get`.
- (analyst) If acceptance 13 fails because HFS refuses or mis-answers the reference example's `status` code filter, stop and report: the sample's requirement is decided in ticket 02 and is not changed here.
- CQRS: one handler per query, named `ListPlaybooks` and `GetPlaybook`; the endpoints only read the Organization and dispatch. Requirement states come only from `IRequirementsChecker`; this ticket never reads HFS itself.
- The requirements of all playbooks are checked for the Organization of the request only (acceptance 8); the catalog itself is the same for every Organization.
- Neither endpoint needs `Idempotency-Key` or changes anything.
- The summary, questions, labels and `neededFor` are answered as the playbook's files give them; the service adds no copy of its own other than the Guide piece's name.
- Vocabulary of AGENTS.md rule 9 in code, messages, logs and the README: Organization, Assistant; never "tenant", "chat", "mapping", "import", "sync".
- Follow the existing structure of the workspace (`Titration.Api/Playbooks/PlaybooksEndpoints.cs`, one folder per query under `Titration.Application/Playbooks`); do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The `installed_playbooks` table, any migration, Install and Remove (`03-install-and-remove/02-install-and-remove`, which also makes `installed` and `installedAt` real).
- The Guide, the working notes, `whenToUse`, the page, calculations and views in any answer: the catalog never shows how a playbook works.
- Report pieces.
- The Playbooks page and any hand-written file in `apps/web` (epic 04).
- Topics as a filter, search, paging, a count of installed playbooks.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `pnpm --filter @titration/web check` is green after the types were regenerated (acceptance 14).
- `services/titration/README.md`: the two operation ids join the list under "Contract", and the Playbooks section describes both endpoints, the states, `fresh` and the 404.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
