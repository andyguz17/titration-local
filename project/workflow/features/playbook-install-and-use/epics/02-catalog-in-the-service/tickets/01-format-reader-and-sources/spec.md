# Ticket 01 · titration reads playbooks from the native folder and the samples folder

Feature: `playbook-install-and-use` · Epic: `02-catalog-in-the-service` · Size: L · Depends on: `01-decision-and-authoring/02-format-template-and-skill`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` ("Contracts fixed here": Folders, A playbook folder, Logs; decisions 2, 4, 5) and `council/2026-11-26-playbook-as-stored-thing.md` beside it
- `AGENTS.md` (rules 2, 8, 9, 11, 12, 13, 14, 20)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md`
- `.agents/skills/playbook-authoring/SKILL.md` and `.agents/skills/playbook-authoring/template/` (the format this ticket reads; written by the ticket this one depends on) and the ADR that ticket's epic adds under `docs/decisions/`
- `services/titration/Titration.Application/Titration.Application.csproj` and `Titration.Infrastructure/Titration.Infrastructure.csproj` (how files are embedded: `page-scope.v1.json`, `Database/Migrations/*.sql`)
- `services/titration/Titration.Application/Analyses/AnalysesOptions.cs` and `services/titration/Titration.Api/Program.cs` (typed configuration, validated at startup)
- `services/titration/Titration.Application/Tasks/` and `Titration.Infrastructure/Tasks/` (the newest module: where a new module's folders go)
- `services/titration/Titration.Tests/Observability/CapturingLoggerProvider.cs` (how a test reads log lines), `Titration.Tests/Tasks/TaskEndpointTests.cs` (how a test host is configured)
- `apphost/apphost.cs` (the `titration` resource, lines 25-33 and 98-100), `apphost/README.md`
- `services/titration/Dockerfile`, `infra/compose/compose.yaml`, `.github/workflows/release.yml` (what a release builds and sets; read to know what must stay untouched)
- `services/titration/README.md`

## Requirement

titration has a catalog of playbooks, read once when the service starts and kept in memory, the same for every Organization. It is read from two sources:

- **Native**: the folders under `services/titration/playbooks/`, embedded in the titration build. In this feature the folder holds only the `README.md` that `01-decision-and-authoring/02-format-template-and-skill` wrote (this ticket does not rewrite it), so the native source gives no playbook; a file directly in the folder is never a playbook.
- **Samples**: the folders under the path in the setting `Playbooks:SamplesPath`, read from disk. Without the setting the samples source does not exist. The apphost sets it for the local stack to the absolute path of `services/titration/playbooks-samples`; tests set it; nothing a release builds or deploys sets it, and the samples are never embedded in the build.

Each playbook folder is read in the format of `.agents/skills/playbook-authoring` (the folder contract of the workflow brief; inside `analyses/<name>/` the files are `page.jsx`, `calculations.json` and `calculations/<calculation name>.sql` or `.py`, as `01-decision-and-authoring/02-format-template-and-skill` fixes them). A read playbook holds everything the later tickets need: the manifest fields, the Guide and working notes texts, the requirements with their `DataRequirement`, each analysis with its page and named calculations, and each view's ViewDefinition.

A playbook that breaks the format is left out of the catalog and reported in one structured Warning log line that names the playbook (its folder name), the source (`native` or `samples`) and the rule it broke. The service starts and serves every other playbook. One Information line at the end of the read says how many playbooks each source gave and how many were left out.

## Acceptance

Each statement is covered by a test in `services/titration/Titration.Tests/Playbooks/` (namespace `Titration.Tests.Playbooks`) whose name is the quoted text.

1. `PlaybookFormatTests`, "The_template_of_the_authoring_skill_is_read_as_a_playbook": the folder `.agents/skills/playbook-authoring/template/`, copied to a folder named after the `id` in its `playbook.json`, is read with no rule broken, and the read playbook carries its `id`, `name`, `version`, `topic`, `madeBy`, `summary`, `whenToUse`, `questions`, its analyses (each with page and calculations), `guide.summary`, the Guide text, the working notes text, its requirements and its views.
2. `PlaybookFormatTests`, "A_playbook_that_breaks_a_rule_is_left_out_and_logged_with_its_id_and_the_rule": a theory with one case per rule of the table under Constraints except `duplicate-id` (eleven cases), the rule's code being the case's argument so the name of each case shows it; in each, the playbook is not in the catalog and exactly one Warning line carries the folder name, the source and that rule's code.
3. `PlaybookFormatTests`, "A_broken_playbook_never_stops_the_others_from_being_read": a folder with one valid and one broken playbook gives a catalog with the valid one; nothing is thrown.
4. `PlaybookSourcesTests`, "Without_SamplesPath_the_catalog_holds_no_playbook": a host started without the setting has an empty catalog (the native folder holds none).
5. `PlaybookSourcesTests`, "With_SamplesPath_the_playbooks_of_that_folder_are_in_the_catalog": a host started with the setting pointing at a folder with one valid playbook has that playbook in its catalog; a file directly in that folder (a `README.md`) is ignored, not reported as broken.
6. `PlaybookSourcesTests`, "A_SamplesPath_that_does_not_exist_is_logged_and_the_service_starts": the host starts, `GET /health` answers 200, the catalog has no sample, and one Warning line names the samples source and the code `samples-path-not-found`; the path itself is in the line.
7. `PlaybookSourcesTests`, "A_sample_with_the_id_of_a_native_playbook_is_left_out": given the same id in both sources, the catalog holds the native one and one Warning line carries the id, the source `samples` and the code `duplicate-id`.
8. `PlaybookShippingTests`, "No_Compose_file_and_no_release_workflow_sets_SamplesPath": no file under `infra/compose/` and neither `.github/workflows/release.yml` nor `services/titration/Dockerfile` contains `SamplesPath` or `playbooks-samples` (any letter case).
9. `PlaybookShippingTests`, "The_samples_are_not_embedded_in_the_build": no embedded resource of the titration assemblies (`Titration.Api`, `Titration.Application`, `Titration.Domain`, `Titration.Infrastructure`) comes from `playbooks-samples`, and no project file of those four mentions `playbooks-samples`.
10. `apphost/apphost.cs` gives the `titration` resource `Playbooks__SamplesPath` with the absolute path of `services/titration/playbooks-samples`, always (no flag turns it on or off); `apphost/README.md` says so in one line.

## Constraints

- The rules and their codes (analyst; the codes are the stable values of the log's rule field, kebab-case). A playbook is checked in this order and reported with the first rule it breaks:

  | Code | Broken when |
  |---|---|
  | `id-not-kebab-case` | the folder name is not lower kebab-case (lower-case letters and digits in groups joined by single `-`, starting with a letter, 63 characters at most) |
  | `manifest-unreadable` | `playbook.json` is absent or is not a JSON object |
  | `manifest-field-missing` | one of `id`, `name`, `version`, `topic`, `madeBy`, `summary`, `whenToUse`, `questions`, `analyses`, `guide.summary` is absent, empty or of the wrong kind (`questions` and `analyses` are lists; an analysis has `name`, `title`, `summary`); the line names the field |
  | `id-mismatch` | `id` is not the folder name |
  | `version-not-semver` | `version` is not `MAJOR.MINOR.PATCH` with numbers only |
  | `guide-missing` | `guide.md` is absent or empty |
  | `working-notes-missing` | `working-notes.md` is absent or empty |
  | `analysis-files-missing` | an entry of `analyses` has no folder `analyses/<name>/`; or the folder lacks `page.jsx` or `calculations.json`; or `calculations.json` is not a list of `{ name, language, parameters, reads }` with `language` `sql` or `python`; or a calculation named there has no `calculations/<name>.sql` (for `sql`) or `calculations/<name>.py` (for `python`); or the folder holds any other file; or a folder under `analyses/` is not listed in `analyses`. The line names the analysis |
  | `requirements-invalid` | `requirements.json` is absent, is not a list or is an empty list; or an item lacks `label`, `neededFor` or `dataRequirement.type`; or `type` is not a FHIR resource type name (`^[A-Z][A-Za-z0-9]{0,63}$`); or `mustSupport` is present and is not a list of non-empty texts; or a `codeFilter` item lacks `searchParam` or has no `code` item with a non-empty `code` |
  | `view-invalid` | a file under `views/` is not JSON, is not a `ViewDefinition`, or its `name` is not the file name without `.json` |
  | `view-name-prefix` | a view's name does not start with the playbook id in snake_case followed by `_` |
  | `duplicate-id` | the id is already in the catalog from the native source |

- Where the authoring skill states a rule this table does not have, the reader does not enforce it at startup; the table is the whole startup check (analyst). An absent or empty `views/` folder is valid; an empty `requirements.json` is not (the skill forbids a playbook without requirements).
- (analyst) The startup check is the format only. The page and calculation checks of ADR 0035's write door need Biome, the code tools and the Organization's views; they run in the test of ticket 02, never at startup.
- (analyst) A `Playbooks:SamplesPath` that is set but is not an existing folder is not a startup failure: acceptance 6. An empty value is the same as no setting.
- (analyst) The catalog is read once at startup; a change to a samples folder shows after a restart. No file watcher.
- (analyst) Log event names: `playbooks.rejected` (Warning; folder name, source, rule code, and the field or analysis the rule names) and `playbooks.catalog_read` (Information; playbooks per source, left out, duration). No content of a playbook file is logged.
- The setting is typed configuration bound from the `Playbooks` section (environment form `Playbooks__SamplesPath`), like the other options of the service.
- The catalog is an application-layer seam the later tickets read (all playbooks by id; one playbook by id); reading files and embedded resources is infrastructure. No endpoint in this ticket.
- Nothing under `infra/`, `.github/workflows/` or `services/titration/Dockerfile` changes. If the Dockerfile's build would carry `playbooks-samples` into the published output, exclude it where the project is built, not by editing the release files.
- Vocabulary of AGENTS.md rule 9 in every text: Organization, Assistant; never "tenant", "chat", "mapping", "import", "sync".
- The catalog is not per Organization and holds no Organization data, so this ticket has no Organization scoping to test; ticket 03 and 04 carry it.
- Follow the existing structure of the workspace (a `Playbooks` folder in each layer); do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The sample playbooks themselves (ticket 02): this ticket's tests write their own playbook folders in a temporary directory.
- Checking requirements against data (ticket 03), endpoints (ticket 04), install, the Assistant's reads.
- Any real playbook in `services/titration/playbooks/`.
- Passing pages and calculations through the write door (ticket 02).
- A version-bump check when a playbook's content changes.
- Changing the format, the skill or the template: a contradiction between the skill and this spec is reported, not resolved here.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; the Aspire check of the `aspire-apphost` skill passes for the apphost change.
- `services/titration/README.md` has a Playbooks section (the two sources, the setting, the rejection log and its codes) and `apphost/README.md` names the setting.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
