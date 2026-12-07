# Install a playbook and have the Assistant use it

Slug: `playbook-install-and-use` · Created: 2026-11-26 · Branch: `feat/playbook-install-and-use` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use` · Slot: 3 · Issue: #380

## Request

`/analyze playbook-install-and-use`: the feature brief `docs/modules/12-playbooks/playbook-install-and-use/brief.md` (the catalog of playbooks, Install and Remove; the Assistant answers with an installed playbook).

## Understanding

A laboratory opens Playbooks and sees the playbooks its installation carries, each with what it answers, what it holds and whether the laboratory's data has what it needs. A playbook whose needs are all met can be installed; from then on the Assistant answers a fitting question with the playbook's analysis and the analysis says which playbook it came from. This feature also fixes what a playbook is as a thing in the repository, how one is written, and ships none: the released catalog is empty, and two sample playbooks exist only for local development and tests.

## Scope

In:
- The decision record and the authoring rules: the playbook format, a template and a repo skill that agents follow strictly to add a playbook.
- The catalog in titration: native playbooks (a folder in the repo, shipped with the product, empty in this feature) and sample playbooks (a folder loaded only on a local stack and in tests).
- Requirements declared as FHIR `DataRequirement` and checked by titration against the Organization's data in HFS.
- Install (only with every requirement met; makes the playbook's views; all or nothing) and Remove.
- The Playbooks page: artboards P1, P2, P11, P12, P13, P14; the menu entry enabled; "Browse playbooks" on Start wired.
- The Assistant: installed playbooks named in the turn context, the Guide read through one MCP tool, the analysis copied by titration with its origin and version.

Out:
- Any real playbook (Tests Pending at Discharge and the rest): content is another role's work and a feature of its own (owner, 2026-11-26).
- Report pieces of a playbook: they arrive with `report-artifact` (owner, 2026-11-26). The artboards still draw them; do not build them.
- Making, editing, publishing a playbook in the product, and Organization-made playbooks: `playbook-studio`. No endpoint creates a playbook.
- A newer version of an installed playbook: `playbook-update`.
- The question groups on Start: `conversation-playbook-questions`. Start keeps saying "No playbooks".
- Offering to install a playbook inside a conversation: never.
- A requirements check inside HFS (titration#463, hfs#3014): tracking only, not to be touched.
- Deleting a playbook's views on Remove: never (saved analyses read them).
- Who may install: one predefined person exists today; pending row 234 stays open.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Where do the playbooks in the catalog come from? | Helios-made playbooks ship inside each Titration release, the same for every installation; Helios keeps adding them. Later a laboratory makes its own, private to its Organization; publishing between laboratories is post-MVP or never | Owner, 2026-11-26. No online catalog, no per-installation loading |
| 2 | What is a playbook as a stored, installed thing? | Council 2026-11-26 (`council/2026-11-26-playbook-as-stored-thing.md`), amended by decisions 4, 6 and 7 below. A folder of files read by titration; titration owns the catalog; Install is one row; the assistant service names installed playbooks in the turn context and reads the Guide through an MCP tool; titration copies the analysis at use and refuses a playbook that is not installed; `origin_version` is written | Three members converged; the page works with the Assistant off; a copy per analysis means Remove never breaks saved work |
| 3 | Are a playbook's reports in this feature? | No. They come to the playbook when `report-artifact` exists | Owner, 2026-11-26 |
| 4 | Which playbooks ship? | None. The released catalog is empty. Native playbooks are tracked in the repo (`services/titration/playbooks/`) and added by pull request ("publishing as Helios" is a pull request, not an admin screen); this feature adds the structure, the template, the strict authoring skill, and sample playbooks that serve as the reference for the rest and can be deleted once real ones exist | Owner, 2026-11-26: no hard-coded content goes to a deploy except what a later content feature adds; everything stored is wiped on every deploy, so repo files are the only thing that survives |
| 5 | How is it verified with an empty catalog? | Locally: integration tests and the local stack load the samples folder (`services/titration/playbooks-samples/`), which no release includes. Two samples: the reference example (every requirement met on the sample data) and a minimal one with an unmet requirement | Owner, 2026-11-26: "es test local". The second sample is the analyst's addition so the missing state can be seen |
| 6 | How are requirements declared and checked? | Declared per playbook as FHIR `DataRequirement` (discussion #436) with a plain-language label and "needed for" sentence, hand-written by the author. Checked by titration with what HFS 0.2.10 has: a count with the code filters as search parameters, and each `mustSupport` element populated in the resource shape. Satisfied = at least one matching resource and every `mustSupport` element populated. No coverage thresholds. `dateFilter` is declared but never blocks an install. The checker sits behind one interface | Owner, 2026-11-26. Views differ per client, FHIR resources do not. HFS needs no change; the exact check in HFS is tracked in titration#463 and hfs#3014 and must not be built |
| 7 | Can a playbook with a missing requirement be installed? | No. Install is off until every requirement is met, and the server checks again at install. When the data cannot be checked, Install is off too | Owner, 2026-11-26 |
| 8 | When are a playbook's views made? | At Install, through ADR 0037's door, named with the playbook's prefix. An identical existing view is reused; a different view under the same name fails the install; a failure removes the views this install made and records nothing. Remove leaves the views | Owner, 2026-11-26 (first question pays no view creation). Overrides the council's "at use"; with decision 7 the data exists, so the door's no-data rule cannot fire |
| 9 | What does Try it now do? | Picking a question opens a new conversation with that question sent | Feature brief, Scope |
| 10 | New playbook | Drawn disabled until `playbook-studio` | Owner rule 2026-11-20 (a drawn control without its function is shown disabled) |
| 11 | Undrawn states | Proposal canvas confirmed 2026-11-26 and folded into the canvas as Version 48: P1 changed (Install off with "Your data is missing 1 thing"; "Available" instead of "Available · receiving"), P11 no playbooks yet, P12 installing, P13 install failed, P14 the data could not be checked. Notices are flat lines aligned with the detail column, never boxed banners. Loading follows the Conversations pattern | Owner, 2026-11-26 |
| 12 | Order of the catalog | By name. Order and topics for a long catalog: pending row | Not designed |

## Contracts fixed here (every ticket uses these names)

**Folders**
- `services/titration/playbooks/<id>/`: native playbooks, embedded in the titration build. Holds only a `README.md` in this feature.
- `services/titration/playbooks-samples/<id>/`: sample playbooks, read from disk only when `Playbooks:SamplesPath` is configured. The apphost sets it for `aspire run`; tests set it; no Compose or release file does.
- `.agents/skills/playbook-authoring/`: `SKILL.md` and `template/` (a complete skeleton playbook).

**A playbook folder** (`<id>` = folder name, lower kebab-case)
- `playbook.json`: `id`, `name`, `version` (semver), `topic`, `madeBy`, `summary`, `whenToUse` (one line for the Assistant), `questions[]`, `analyses[]` (`name` = its folder, `title`, `summary`), `guide.summary`.
- `guide.md`, `working-notes.md`.
- `requirements.json`: a list of `{ label, neededFor, dataRequirement }`; `dataRequirement` is a FHIR DataRequirement (`type`, `mustSupport[]`, `codeFilter[]` with `searchParam` and `code[]`, optional `dateFilter[]`).
- `analyses/<name>/`: the page and its named calculations, in the shape ADR 0035's write door takes (ticket 01/02 fixes the file names).
- `views/<view_name>.json`: one SQL-on-FHIR ViewDefinition each; `<view_name>` starts with the playbook id in snake_case.

**Samples**
- `example-lab-reports-by-status`: the reference example; every requirement met on the local sample data; one analysis, one view at least.
- `example-missing-data`: minimal; one requirement on a resource type the local sample data does not hold.

**Titration endpoints** (all scoped to the Organization of the request)
- `GET /playbooks` (`?fresh=true` checks the data again): each playbook with `id`, `name`, `topic`, `version`, `madeBy`, `analyses` (count), `state` (`installed`, `ready`, `missing`, `unchecked`), `missingCount`. Ordered by name.
- `GET /playbooks/{id}`: the same plus `summary`, `questions`, `pieces` (each analysis and the Guide, one line each), `requirements` (`label`, `neededFor`, `state`: `available`, `missing`, `unchecked`), `installedAt`. 404 for an unknown id.
- `POST /playbooks/{id}/install`: 200 with the detail. 404 unknown. 409 `already-installed`. 409 `requirements-not-met`. 503 `requirements-unchecked`. 409 `view-name-taken`. 502 `views-not-made`. Nothing is recorded and no view of this install remains on any failure.
- `DELETE /playbooks/{id}/install`: 204, also when it was not installed. 404 unknown id.
- `GET /playbooks/installed`: `id`, `name`, `version`, `whenToUse`; read by the assistant service on each turn.
- `GET /playbooks/{id}/guide`: Guide, working notes and the analyses by name; 404 when not installed. Behind the MCP tool `titration_read_playbook`.
- `titration_create_page_analysis` with a playbook origin names the playbook and the analysis; titration copies the page and calculations, stores `origin_kind = playbook`, `origin_name` = the playbook's name, `origin_version` = the installed version, and refuses (`playbook-not-installed`) when it is not installed. The model never retypes a playbook's page.

**Persistence**: next free migrations; `installed_playbooks (organization_id, playbook_id, version, installed_at)`, primary key starting with `organization_id` (ADR 0011); `analyses.origin_version`.

**Logs**: structured, no PHI: playbook id, version, Organization, outcome, duration, the rejection code.

**Copy** (from the artboards; vocabulary of AGENTS.md rule 9): states `Installed`, `Ready to install`, `1 thing missing` / `N things missing`, `Not checked`, `Installing`; `Your data is missing 1 thing`; `Installed just now`; `Not installed` + `Something it needs could not be prepared in your data. Nothing was changed.`; `Your data could not be checked just now` + `Install waits until it is.` + `Check again`; `No playbooks yet` + `Playbooks made with clinical experts are listed here as they are released. Until then the Assistant answers from your data.`

**Slot 3 URLs**: web `http://localhost:5474`, titration `http://localhost:5462`, assistant `http://localhost:3300`, mcp `http://localhost:5460`, HFS `http://localhost:5470`.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/decisions`, `.agents/skills/playbook-authoring` | The ADR, the format and the authoring rules | `docs/decisions/README.md`, `0000-template.md`, ADR 0020, 0035, 0037, 0011, 0016; `council/2026-11-26-playbook-as-stored-thing.md` in this folder; discussion #436 |
| `services/titration` | Catalog, requirements, install, remove, the Assistant's reads, analysis origin | `.agents/skills/backend/SKILL.md`; `Titration.Api/Tasks/TasksEndpoints.cs` and `Application/Tasks`, `Infrastructure/Tasks`, migration `030_tasks.sql` (newest module); `Application/Analyses/CreateView/CreateViewHandler.cs`, `ViewRejections.cs`, `Infrastructure/Hfs/HfsViewWriter.cs`, `HfsCalls.cs`; `Application/Analyses/GetResourceShape`, `GetDataShape`; `Application/Analyses/CreatePageAnalysis/*`, `Domain/Analyses/Pages/AnalysisOrigin.cs`, migration `036_page_analyses.sql`; `Titration.Tests/Tasks/*`; `services/titration/README.md` |
| `services/mcp` | `titration_read_playbook`, the playbook origin of `titration_create_page_analysis` | `services/mcp/Titration/PageAnalysisTools.cs`, `ViewTools.cs`, `Program.cs`, `Titration.Mcp.Tests` |
| `services/assistant` | Installed playbooks in the turn context; the skill text | `src/conversation/infrastructure/organization-clock.ts` (the per-turn read to imitate), `system-prompt.ts`, `harness-agent-factory.ts`, `.agent/skills/product/analysis-page/SKILL.md` (line 68), `.agent/README.md`, ADR 0020 and its 2026-11-18 amendment |
| `apps/web` | The Playbooks page, the menu entry, Browse playbooks | `.agents/skills/ui/SKILL.md`; `docs/design/modules/12-playbooks/brief.md`; artboards `Playbooks*.dc.html` in `docs/design/mockups/conversation-first/project/`; `src/pages/tasks/*` and `src/stores/tasks.ts` (list and detail to imitate); `src/shell/entries.ts:78`, `router.tsx`, `router.test.ts:85`, `AppSidebar.test.tsx`; `src/pages/conversation/StartPage.tsx`, `NoPlaybooksYet.tsx`; `src/services/titration/openapi.gen.ts` |
| `packages/ui` | Requirement line and piece line | `src/components/list-detail`, `item/list-row.tsx`, `badge`, `empty`, Storybook conventions in the `ui` skill |
| `apphost` | `Playbooks:SamplesPath` on the local stack | `.agents/skills/aspire-apphost/SKILL.md`, `apphost/apphost.cs` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-decision-and-authoring` | The decision is recorded and anyone can write a playbook from the template and the skill | 2 |
| `02-catalog-in-the-service` | Titration lists the playbooks with their state for the Organization | 4 |
| `03-install-and-remove` | A playbook installs only with its needs met, with its views, all or nothing; Remove undoes the install | 2 |
| `04-playbooks-page` | The Playbooks page in every state the artboards draw | 4 |
| `05-assistant-uses-a-playbook` | A fitting question is answered with the installed playbook and says so | 2 |

## Design gaps recorded

Canvas Version 48 carries P1 (changed) and P11 to P14. Rows of `docs/design/05-pending.md`: 214 and 226 answered for Playbooks, 237 updated, and new rows for the order and topics of a long catalog, where Organization-made playbooks are stored, the exact requirements check in HFS, and report pieces of a playbook (numbers in the commit `docs(design): pending rows raised by /analyze playbook-install-and-use`).

## Open questions

None. The briefing does not end with open questions.
