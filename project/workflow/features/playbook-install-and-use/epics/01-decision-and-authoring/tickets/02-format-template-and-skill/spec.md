# Ticket 02 · The playbook format, the template and the authoring skill

Feature: `playbook-install-and-use` · Epic: `01-decision-and-authoring` · Size: M · Depends on: `01-decision-and-authoring/01-adr`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` ("Contracts fixed here": Folders, A playbook folder, Samples; decisions 4, 5, 6, 8)
- `docs/decisions/*-playbooks-as-files-in-titration.md` (the record of ticket `01-adr`)
- `AGENTS.md` (rules 3, 8, 9, 13 and the Skills section with its table)
- `.agents/skills/README.md` (the table and "Adding a skill") and `.agents/skills/backend/SKILL.md`, `.agents/skills/release/SKILL.md` (the form of a skill)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (Decision points 1, 2 and 5: what a page and a calculation are, what the write door refuses)
- `services/titration/Titration.Application/Analyses/CreatePageAnalysis/` (the three files), `Analyses/WritePage/WritePageCommand.cs`, `Analyses/WriteCalculation/WriteCalculationCommand.cs` (the fields a page and a calculation are written with: source; name, language, code, parameters, reads)
- `services/mcp/Titration/PageAnalysisTools.cs` (the same fields as the Assistant names them; parameter types `text`, `number`, `date`; languages `sql`, `python`)
- `docs/decisions/0037-views-made-by-the-assistant.md` and `services/titration/Titration.Application/Analyses/CreateView/` (what a view definition must be to pass the door)
- `packages/ui/schemas/page-scope.v1.json` (what a page may use)
- `docs/design/modules/12-playbooks/brief.md` ("Summary": Guide, analyses, requirements, working notes)
- `https://github.com/HeliosSoftware/titration/discussions/436` (requirements as FHIR `DataRequirement`; read with `gh api`), and the FHIR R4 `DataRequirement` datatype

## Requirement

The playbook format is written down once and can be followed without asking anyone: a README in the folder where native playbooks live, a repo skill `playbook-authoring` that an agent follows strictly to add a native playbook, and a template folder that is a complete skeleton playbook. The file names inside `analyses/<name>/` are fixed here for the whole feature. No code and no playbook.

## Acceptance

1. `services/titration/playbooks/README.md` exists and is the only file under `services/titration/playbooks/`. It says: the folder holds native playbooks, one folder per playbook, shipped with every release to every Organization; this feature ships none; samples live in `services/titration/playbooks-samples/`, are loaded only when `Playbooks:SamplesPath` is configured (the local stack and tests) and are in no release; a native playbook is added by pull request following `.agents/skills/playbook-authoring/SKILL.md`; a change to the content of a playbook (any file of its folder) needs a higher `version` in its `playbook.json`; it links the decision record.
2. `.agents/skills/playbook-authoring/SKILL.md` exists with a frontmatter whose `name` is `playbook-authoring` and whose `description` is one sentence saying when to use it; its body is under 150 lines and is a numbered procedure.
3. The skill's procedure covers, each as a step or a rule an agent cannot miss:
   - copy `.agents/skills/playbook-authoring/template/` to `services/titration/playbooks/<id>/`; `<id>` is lower kebab-case and equals `id` in `playbook.json`;
   - every file of the format with what goes in it, by the names of "Contracts fixed here" and of Constraints below;
   - `playbook.json` fields: `id`, `name`, `version` (semver, `1.0.0` for a new playbook), `topic`, `madeBy`, `summary`, `whenToUse` (one line read by the Assistant to decide whether a question fits), `questions[]`, `analyses[]` (`name` equal to the folder under `analyses/`, `title`, `summary`), `guide.summary`;
   - requirements: `requirements.json` is a list of `{ label, neededFor, dataRequirement }`; `dataRequirement` is a FHIR `DataRequirement` with `type`, `mustSupport[]`, `codeFilter[]` where each filter names a `searchParam` and its `code[]`, and an optional `dateFilter[]` that never blocks an install; `label` and `neededFor` are written by hand in plain language for a person of the laboratory; one requirement per resource type the calculations read, at least;
   - a playbook is never shipped without requirements: an empty or absent `requirements.json` is not allowed;
   - views: one SQL-on-FHIR ViewDefinition per file `views/<view_name>.json`, the file name equal to the view's `name`, `<view_name>` starting with the playbook id in snake_case followed by `_`; a calculation reads only the playbook's own views;
   - what CI checks: the titration tests (`pnpm --filter @titration/titration test`) read every playbook of `services/titration/playbooks/` and `services/titration/playbooks-samples/` and fail on a file missing or misnamed, on a page or calculation the write door of ADR 0035 refuses, and on a view the door of ADR 0037 refuses;
   - a change to a shipped playbook bumps `version`;
   - vocabulary of AGENTS.md rule 9 in every text a person reads (`name`, `summary`, `questions`, `label`, `neededFor`, the Guide);
   - what the skill is not for: sample playbooks' loading, Organization-made playbooks, reports.
4. `.agents/skills/playbook-authoring/template/` holds exactly these eight files and nothing else: `playbook.json`, `guide.md`, `working-notes.md`, `requirements.json`, `analyses/example-analysis/page.jsx`, `analyses/example-analysis/calculations.json`, `analyses/example-analysis/calculations/example_count.sql`, `views/your_playbook_id_example.json`.
5. Every `.json` file of the template parses as JSON. `playbook.json` has every field of acceptance 3 with placeholder text, `id` `your-playbook-id`, `version` `1.0.0`, and one entry in `analyses` whose `name` is `example-analysis`. `requirements.json` has one entry with `label`, `neededFor` and a `dataRequirement` that has `type`, a non-empty `mustSupport`, and one `codeFilter` with `searchParam` and `code`. `views/your_playbook_id_example.json` has `"resourceType": "ViewDefinition"`, `"name": "your_playbook_id_example"` and a `resource`. `calculations.json` has one entry with `name` `example_count`, `language` `sql`, `parameters` and `reads`.
6. The template's `page.jsx` is one JSX module with `export default function Page`, imports only from `@helios/ui/page` (and `react` if it needs it), asks for the calculation `example_count` through `useCalculation`, and uses none of the syntax ADR 0035 point 5 forbids. `example_count.sql` is one `SELECT` that reads `your_playbook_id_example`.
7. `guide.md` and `working-notes.md` of the template carry headings and placeholder sentences that say what each file is for: the Guide is what the Assistant reads to answer with the playbook (when it fits, what each analysis answers, how to read its numbers, what it must not conclude); the working notes are the author's record (sources, clinical expert, decisions, what was left out).
8. `.agents/skills/README.md` has a row for `playbook-authoring/` in its table and `AGENTS.md` has a row naming `playbook-authoring` in its Skills table.
9. The decision record of ticket `01-adr` or the README of acceptance 1 is the only place the reasons live: the skill and the README link the record instead of repeating why.

## Constraints

- File names inside `analyses/<name>/` (analyst; the workflow brief leaves them to this ticket). They follow the fields of ADR 0035's write doors one to one:
  - `page.jsx`: the page source, as `titration_write_page` takes it.
  - `calculations.json`: a list, in the order the calculations are written (a calculation after the ones it reads), of `{ name, language, parameters, reads }`; `language` is `sql` or `python`; `parameters` is a list of `{ name, type }` with `type` `text`, `number` or `date`, empty when none; `reads` is the list of calculation names a Python calculation reads, empty for SQL.
  - `calculations/<calculation name>.sql` or `calculations/<calculation name>.py`: the code of each calculation named in `calculations.json`, the extension matching its `language`. Nothing else in the folder.
  - `<name>` of the analysis folder is lower kebab-case; a calculation name is lower snake_case, as a page asks for it.
- The skill states these names as the format. If reading the write doors shows a field they require that this list lacks, add it to `calculations.json` and say so in the report; do not rename the three files.
- The template is not a playbook of the catalog: it lives under `.agents/` and nothing loads it. Its `id` `your-playbook-id` does not equal its folder name `template` on purpose; the skill's first step says to rename (analyst).
- Placeholders are plain sentences in angle brackets inside string values (for example `"<One sentence: what this playbook answers>"`), never comments in JSON.
- The template's view selects from a resource type with two or three columns and no filter; it is a skeleton, not a clinical definition. Use `Observation` as the placeholder type in the view and in the requirement (analyst), with a placeholder code such as `"<system>|<code>"` split into `system` and `code` as FHIR `Coding`.
- The CI check itself is built by `02-catalog-in-the-service/02-sample-playbooks-and-ci-check`; this ticket only describes it in the words of acceptance 3 and adds no test.
- `services/titration/playbooks/README.md` must not be picked up as a playbook: it is a file, and a playbook is a folder; say so in the README in one sentence.
- Skill form: `.agents/skills/README.md`, "Adding a skill" (numbered steps, files by path, the checks that say it worked, under 150 lines, link instead of copy). The row texts: README table `| \`playbook-authoring/\` | Adding or changing a native playbook under \`services/titration/playbooks/\`: the files, the names, requirements, views, what CI checks |`; AGENTS.md table `| Adding or changing a native playbook | \`playbook-authoring\` |` (analyst).
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization; never "chat", "tenant", "mapping", "sync"; "import" only for a JSX import statement.
- English only. No PHI and no real patient value in any placeholder.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any code: the format reader, the catalog, `Playbooks:SamplesPath`, the csproj embedding, the CI check (epic 02).
- The folder `services/titration/playbooks-samples/` and the two sample playbooks (epic 02).
- A real playbook, report pieces, anything of `playbook-studio` or `playbook-update`.
- A JSON Schema for `playbook.json` or `requirements.json`.
- Changing `services/titration/README.md` (the ticket that adds behaviour updates it).

## Definition of done

- The README, the skill, the eight template files and the two table rows exist as described.
- `python3 -I -m json.tool` accepts each of the four JSON files of the template.
- `pnpm check` from the root stays green; no test is added, because nothing behaves differently.
- No TODOs, no commented-out text, no statement about behaviour that this feature does not build.
- Nothing committed; the report lists the files touched and any field added to `calculations.json`.
