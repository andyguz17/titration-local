# Ticket 01 · The decision record for playbooks

Feature: `playbook-install-and-use` · Epic: `01-decision-and-authoring` · Size: S · Depends on: none

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` ("Decisions from the briefing" rows 1 to 8, "Contracts fixed here", "Scope")
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/council/2026-11-26-playbook-as-stored-thing.md` (Verdict, Because, Dissent, Reopen if)
- `AGENTS.md` (rules 3, 4, 8, 9, 13)
- `docs/decisions/README.md` (format, index table, the dated lines at the end) and `docs/decisions/0000-template.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (the amendment of 2026-11-18, "The turn context travels with the person's message")
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (lines 28 and 36: playbooks installed with nobody watching; reopen when one Organization's page runs in another)
- `docs/decisions/0037-views-made-by-the-assistant.md` (line 41: "Later: a playbook may make the views it needs when it is installed…")
- `docs/decisions/0011-postgresql-for-service-persistence.md`, `docs/decisions/0016-product-first-assistant-deferral.md`
- `docs/design/05-pending.md` (the rows raised by `/analyze playbook-install-and-use`: search the file for `playbook-install-and-use`)

## Requirement

One architecture decision record exists in `docs/decisions/` that says what a playbook is as a stored and installed thing, so that every later ticket and every later feature (`playbook-studio`, `playbook-update`, `report-artifact`) reads one place. It records the council's verdict of 2026-11-26 and the owner's decisions 1, 3, 4, 5, 6, 7 and 8 of the workflow brief, and says plainly where the owner overrode the council. Documentation only.

## Acceptance

1. Given the worktree, when `docs/decisions/` is listed, then exactly one file ends in `-playbooks-as-files-in-titration.md`; its number is the next free four-digit number on the branch and its first line is `# NNNN · <title>` with that number.
2. The record has `**Status:** Proposed`, `**Date:** 2026-11-26` and the sections `## Context`, `## Decision`, `## Alternatives considered`, `## Consequences`, in the template's order.
3. The Decision section states, each as its own numbered point:
   - a playbook is a read-only folder of files (`playbook.json`, `guide.md`, `working-notes.md`, `requirements.json`, `analyses/<name>/`, `views/`); native playbooks live in `services/titration/playbooks/<id>/` and are embedded in the titration build; titration owns the catalog and the web reads it through titration (council);
   - Helios-made playbooks ship inside each release, the same for every installation; there is no online catalog (decision 1);
   - this feature ships no playbook: the released catalog is empty; a native playbook is added by pull request; samples live in `services/titration/playbooks-samples/`, are read only when `Playbooks:SamplesPath` is configured and are in no release (decisions 4 and 5);
   - reports are not a piece of a playbook until `report-artifact` (decision 3);
   - requirements are declared as FHIR `DataRequirement` with a label and a "needed for" sentence, and checked by titration against the Organization's data in HFS: satisfied means at least one matching resource and every `mustSupport` element populated; no coverage thresholds; `dateFilter` is declared and never blocks an install; the checker sits behind one interface (decision 6);
   - Install is refused until every requirement is met and when the data cannot be checked; the server checks again at install (decision 7);
   - Install writes one row `installed_playbooks (organization_id, playbook_id, version, installed_at)` and makes the playbook's views through ADR 0037's door, named with the playbook's prefix; an identical existing view is reused, a different view under the same name fails the install, a failure removes the views this install made and records nothing; Remove deletes the row and leaves the views (decision 8 and council);
   - the assistant service names the Organization's installed playbooks in the turn context on each turn and reads the Guide through the MCP tool `titration_read_playbook`; the system prompt stays identical on every turn;
   - titration copies the page and calculations when a playbook is used, writes `origin_kind`, `origin_name` and `origin_version`, and refuses a playbook that is not installed; the model never retypes a playbook's page.
4. The record holds one table whose header is `| | Native | Organization-made |` and whose five rows are, in this order, "Where it lives", "Who sees it", "How it is made", "How it changes", "What a deploy does to it", filled as in Constraints.
5. The record names each place where the owner overrode the council, with the council's position beside it: views at Install (council: at use); a strict requirement gate (council: a playbook with a thing missing could be installed); requirements as `DataRequirement` checked by titration with counts and populated elements (council: against the data shape); no playbook shipped (council assumed shipped ones).
6. The record says it amends ADR 0020 and answers ADR 0035 (both lines) and ADR 0037 (its "Later" line), and the files of ADR 0020, 0035 and 0037 each gain one line dated 2026-11-26 that links the new record: in 0020 an amendment section in the form of its 2026-11-18 one, saying the turn context also names the Organization's installed playbooks (id, name, version, when to use) and that the system prompt is unchanged; in 0035 and 0037 a dated line under Consequences.
7. The record links `https://github.com/HeliosSoftware/titration/issues/463` and `https://github.com/HeliosSoftware/hfs/issues/3014` and says both are tracking only: the exact check inside HFS is not built by this feature.
8. `docs/decisions/README.md` has a row for the record in its index table, after the last row, and one dated line `2026-11-26: ADR NNNN records …` at the end of the file that names the amendment to ADR 0020.
9. Alternatives considered names options B (rows in the database with shared `'*'` rows) and C (an Assistant skill folder owned by the assistant service) with why each lost, and the two dissents (a content hash on the install row; `origin_version` left to `playbook-update`). Consequences carries the council's two "Reopen if" conditions.

## Constraints

- File name: `NNNN-playbooks-as-files-in-titration.md`. Title line: `# NNNN · A playbook is a folder of files in titration, installed per Organization` (analyst).
- Number: the next free number in `docs/decisions/` on this branch (0038 when the newest is 0037). Another open branch may take the same number; do not look for it and do not renumber anything. Say the number in the report.
- The table of acceptance 4 is filled with these facts and no others (analyst, from decisions 1 and 4 and the pending rows):

  | | Native | Organization-made |
  |---|---|---|
  | Where it lives | A folder in the repository, `services/titration/playbooks/<id>/`, embedded in the titration build | Stored in the product for its Organization; where exactly is not decided (`playbook-studio`, pending row) |
  | Who sees it | Every Organization of every installation of that release | Only the Organization that made it |
  | How it is made | A pull request that follows the skill `playbook-authoring` | In the product, with `playbook-studio`; not built |
  | How it changes | A pull request with a version bump; it reaches a laboratory with the next release | In the product; not designed |
  | What a deploy does to it | The catalog becomes the one of the release; what was installed is wiped with the rest of the stored data | Wiped with the rest of the stored data today; `playbook-studio` must settle it before one exists |

- The pending row is cited by its number, read from `docs/design/05-pending.md`; if no row about where Organization-made playbooks are stored is on the branch, write "pending row raised by this feature" without a number.
- Under one screen where possible, as the README of the folder asks: link the workflow facts to `docs/modules/12-playbooks/playbook-install-and-use/brief.md` and the design brief; do not copy endpoint lists, status codes or copy texts into the record. Never link or name a path under `.claude/`: the council is cited as "a council (simplicity, robustness, coherence) on 2026-11-26", the way ADR 0035 does.
- Earlier records are not rewritten: ADR 0020, 0035 and 0037 only gain the dated lines of acceptance 6.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization; never "chat", "tenant", "mapping", "import", "sync".
- English only. No source code is touched.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The file names inside `analyses/<name>/` and the authoring rules: ticket `02-format-template-and-skill`.
- Any change under `services/`, `apps/`, `packages/`, `apphost/`.
- Editing `docs/design/05-pending.md`, the briefs or `ROADMAP.md`.
- Deciding where Organization-made playbooks are stored, or anything of `playbook-update`.
- Commenting on or editing titration#463 or hfs#3014.

## Definition of done

- The record, its index row and dated line, and the three dated lines in ADR 0020, 0035 and 0037 exist.
- Every relative link in the new record resolves to a file on the branch.
- `pnpm check` from the root stays green; no test is added, because nothing behaves differently.
- No stale statement left behind: ADR 0037's "Names across playbooks and what happens on uninstall are not designed" is answered by the new dated line, not deleted.
- Nothing committed; the report lists the files touched and the ADR number.
