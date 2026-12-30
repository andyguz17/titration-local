# Ticket 04 · Working notes, Source and Download

Feature: `playbook-studio` · Epic: `04-guide-and-source` · Size: M · Depends on: `04-guide-and-source/02-guide-store-and-tools`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` ("Behaviour": the working notes) and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decision 3: Download; Givens: the files of ADR 0038's format, requirements worked out on the server)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` and `.agents/skills/ui/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` ("Patterns fixed here": what the Assistant writes for itself stays under Source), `docs/decisions/0038-playbooks-as-files-in-titration.md`, `docs/decisions/0037-views-made-by-the-assistant.md`
- Artboards: `docs/design/mockups/conversation-first/project/Studio-Source.dc.html` and, until epic 01 folds it in, `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/proposal/project/Source-Download.dc.html`
- The format of a native playbook, file by file: `.agents/skills/playbook-authoring/SKILL.md` and its `template/`, `services/titration/playbooks/README.md`, one whole example `services/titration/playbooks/tests-pending-at-discharge/`, `services/titration/Titration.Infrastructure/Playbooks/` (`PlaybookFormat.cs`, `PlaybookFolder.cs`, `PlaybookRules.cs`), and the tests that judge a folder: `services/titration/Titration.Tests/Playbooks/` (`PlaybookFormatTests.cs`, `PlaybookContentCheck.cs`, `PlaybookContentTests.cs`, `PlaybookViewsMatchRequirementsCheck.cs`, `PlaybookFolders.cs`)
- The specs this ticket builds on: `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/epics/02-studio-and-draft/tickets/01-draft-store/spec.md`, `.../03-studio-mode-in-conversation/spec.md` (the Source tab), `.../03-pieces/tickets/03-report-as-piece/spec.md` (`reports/<name>/report.md`), `.../04-guide-and-source/tickets/02-guide-store-and-tools/spec.md` (`guide.md`), `.../05-about-and-publish/tickets/01-derived-requirements/spec.md` (`requirements.json`), `.../05-about-and-publish/tickets/03-publish-and-install/spec.md` (Publish stores the same files)
- `services/titration/Titration.Application/Playbooks/`, `services/titration/Titration.Api/Playbooks/PlaybooksEndpoints.cs`, a route that answers a file: `GET /analyses/{id}/runs/{runId}/outputs/{name}/csv` in `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs`
- `services/mcp/Titration/PlaybookTools.cs`, `services/mcp/README.md`, `services/assistant/.agent/agents/assistant.md`, the studio skill under `services/assistant/.agent/skills/product/`
- `apps/web/src/pages/conversation/AnalysisSource.tsx` (the read-only file view of `analysis-artifact`: `FileTabs`, `FileTab`, `CodeBlock` of `@helios/ui/code`), `ReportSource.tsx`, `apps/web/README.md` ("Rules", "Stores", how `titrationHttp.readBytes` reads a file with the identity headers), `apps/web/src/shell/boundary.test.ts`

## Requirement

The Assistant keeps working notes for the playbook; the expert can read every file of the playbook under Source; Download gives the playbook as one file.

**The working notes.**

1. Use case `WritePlaybookNotes`: `PUT /playbook-drafts/{id}/working-notes` with `{ text }` replaces the notes with the whole text (Markdown) and answers 200. Refusals: 404 `draft_not_found`, 409 `draft_published`, 400 for an empty text. `updatedAt` of the draft moves.
2. Tool `titration_write_playbook_notes` (`draftId`, `text`), in the MCP class `PlaybookDraftTools`: line `Wrote the working notes of <draft name>`, data `{ written: true }`, title "Titration: ...", `readOnlyHint` false. Its `[Description]` says what the notes hold (which piece answers what, the calculations and what they read, what was learned while building, what happens when data is missing), that nobody has to read them, and that they are written again whenever a piece changes. `services/mcp/README.md` lists it; it is on the Assistant's allow-list; the skill `services/assistant/.agent/skills/product/playbook-studio/SKILL.md` says the same facts and that mechanics go here and never in the Guide. No sequence of calls is scripted.
3. Before any notes are written, `working-notes.md` is the one heading `# Working notes · <draft name>` (derived copy, after the board's first line).

**The files of the playbook (the package).** One builder, owned by this ticket, makes from the draft as it is now the files a native playbook folder has, in the native format in full; the list, the single file and Download use it here, and Publish (`05-about-and-publish/03`) reuses it and installs what it gives through the existing install path, so they never disagree.

4. The files, with paths relative to the playbook's folder:
   - `playbook.json`: `id` (the draft's name in lower kebab-case), `name`, `version` `1.0.0`, `madeBy` (the Organization's name), `summary` and `whenToUse` (the draft's `purpose`), `questions` and `topic` (read from the draft, where the Assistant writes them with `titration_write_playbook_about`, ticket `05-about-and-publish/02`; `topic` may be empty and is then written empty), `analyses[]` (`name` in lower kebab-case from the analysis's title, `title`, `summary`), `reports[]` when the draft has a report piece, `guide.summary`;
   - `guide.md`: the Guide as ticket 02 renders it, only once the Guide is drafted; a Guide never drafted has no `guide.md` in the list or in the zip, and nothing here fails for it;
   - `working-notes.md`;
   - `requirements.json`: the requirements of the draft, taken through a port that this ticket defines and that answers an empty list until ticket `05-about-and-publish/01` supplies the worked-out ones;
   - for each analysis piece: `analyses/<name>/page.jsx` (the page source of its newest version), `analyses/<name>/calculations.json`, and `analyses/<name>/calculations/<calculation_name>.sql` or `.py`;
   - `views/<view_name>.json`: one file per view the calculations read, with no `id` and no `url`, named as the format asks (the playbook id in snake_case, `_`, then the view's own name), and the calculations of the package read the views by those names;
   - for each report piece: `reports/<name>/report.md` (ticket `03-pieces/03`).
5. A draft that can be published (at least one analysis, every piece runs, the Guide drafted, no question open, About filled, requirements worked out) gives files that pass the existing playbook format and content checks when placed under `services/titration/playbooks/<id>/`. An unfinished draft still lists and downloads what it has.
6. Use case `ListPlaybookDraftFiles`: `GET /playbook-drafts/{id}/files` answers `{ playbookId, files: [ { path, name, language, group } ] }`, in this order: the Guide when it is drafted (`group` `guide`, `name` `Guide`), the working notes (`notes`, `Working notes`), then for each analysis its page (`page`, `Page · <analysis title>`; derived copy, the board reads "Page · analysis") followed by its calculations (`calculation`, the calculation's name), then each report layout (`report`, `Report layout`, or `Report layout · <report title>` when there are several; the second is derived copy), then the rest (`other`: `playbook.json`, `requirements.json`, `analyses/<name>/calculations.json`, the views) with their file name as `name`. `language` is `markdown`, `jsx`, `sql`, `python` or `json`.
7. Use case `ReadPlaybookDraftFile`: `GET /playbook-drafts/{id}/files/{path}` (the path may hold `/`) answers `{ path, name, language, content }`; 404 `file_not_found` for a path the list does not hold.
8. Use case `DownloadPlaybookDraft`: `GET /playbook-drafts/{id}/download` answers 200 `application/zip` with `Content-Disposition: attachment; filename="<playbookId>.zip"`. The entries of the zip are exactly the `path` values of the list, at the root of the zip (no folder around them), each with the content the single-file route gives.
9. The three read routes keep working after Publish: for a draft whose status is `published` they answer the files as they were published. They are scoped by `X-Organization-Id`; 404 `draft_not_found` otherwise.

**Source in the studio** (`apps/web`, the Source tab of ticket `02-studio-and-draft/03`, which defines `view=source` and reserves `file=`):

10. Source shows the file tabs of the artboard, one per file of the groups `guide`, `notes`, `page`, `calculation` and `report`, in the list's order: `Guide`, `Working notes`, `Page · <analysis title>`, each calculation with its language beside the name (`SQL`, `Python`), `Report layout`. Files of the group `other` have no tab; they are in the download.
11. The file shown is in the address as `file=<path>`; with no `file` the first tab is shown (the Guide, or the working notes while the Guide is not drafted, when there is no `Guide` tab). `file=working-notes.md` opens on the working notes (the link `See them in Source` of ticket 03). A `file` the list does not hold is dropped from the address. A reload keeps the file.
12. The file's text is drawn by the same read-only view the analysis's Source uses: monospaced, one numbered line per line of the file, nothing can be typed, no editing control. That view is shared, not copied; the analysis's and the report's Source do not change.
13. `Download` is at the right of the file tabs, on the same row. Pressing it saves `<playbookId>.zip`, read from `GET /playbook-drafts/{id}/download` with the identity headers. While it is being read the control is disabled; when it fails, the line `The playbook could not be downloaded. Try again.` shows under the tabs (derived copy: no board draws the failure). Everyone sees Download.
14. The strip of pieces is not drawn in Source (the artboard draws the file tabs in its place); the header and the studio's tabs do not change. After a turn of the Conversation ends, the list and the file shown are read again.
15. `apps/web/README.md` describes Source of the studio in "Conversation pages"; `services/titration/README.md` ("Playbooks") names the routes; ADR 0038's amendment (written in this feature's pull request) says Download gives the folder of a native playbook.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The MCP server lists `titration_write_playbook_notes`; calling it with a text answers `written: true`, and `GET /playbook-drafts/{id}/files/working-notes.md` then answers that text as `content`.
2. `GET /playbook-drafts/{id}/files` of a draft with one analysis and a drafted Guide lists `guide.md` (`Guide`), `working-notes.md` (`Working notes`), `analyses/<name>/page.jsx` (`Page · <title>`), one entry per calculation, `playbook.json`, `requirements.json`, `analyses/<name>/calculations.json` and at least one `views/*.json` when a calculation reads a view, in the order of point 6.
3. `GET /playbook-drafts/{id}/download` answers 200 with `application/zip`; the entries of the zip equal the paths of the list; `playbook.json` in it holds `id`, `name`, `version` `1.0.0` and `analyses` whose `name` matches the folder under `analyses/`; every calculation named in `calculations.json` has its file; every view file name starts with the id in snake_case followed by `_`.
4. Before the Guide is drafted the list and the zip hold no `guide.md`, `GET …/files/guide.md` answers 404 `file_not_found` and Source opens on `Working notes`. A path that is not listed answers 404 `file_not_found`; a draft of another Organization answers 404.
5. Source shows the tabs `Guide`, `Working notes`, `Page · <title>` and one per calculation with its language, with the Guide first; `file=working-notes.md` shows the notes with numbered lines; typing inserts nothing.
6. `Download` is on the row of the file tabs; pressing it asks `GET …/download` and gets 200.
7. A test builds the package of a publishable draft and passes it through the format and content checks the native playbooks pass.

## Constraints

- Every query and command is scoped by `X-Organization-Id`.
- The shared contract is fixed: `GET /playbook-drafts/{id}/files`, `GET /playbook-drafts/{id}/files/{path}`, `GET /playbook-drafts/{id}/download`, `titration_write_playbook_notes`. This ticket adds `PUT /playbook-drafts/{id}/working-notes` and `file=` in the address.
- One builder of the package, owned by this ticket, for the list, the file, Download and Publish. This ticket is implemented before `05-about-and-publish/01`: the builder asks a port for the requirements, the port answers an empty list here, and 05/01 supplies the worked-out ones behind the same port without changing the builder. The validation runs on the finished feature and expects a `requirements.json` that is not empty.
- The playbook id is the kebab case of the name, the version `1.0.0`, `madeBy` the Organization's name; each view is `views/<id_snake>_<view>.json` and the packaged calculations read the views by those names.
- Shared error codes: 404 `draft_not_found` for a draft the Organization does not have, 409 `draft_published` for any write on a published draft.
- Use cases live under `services/titration/Titration.Application/Playbooks/Drafts/`, the studio tools in the MCP class `PlaybookDraftTools`, and what the Assistant knows about them in `services/assistant/.agent/skills/product/playbook-studio/SKILL.md`; a tool this ticket adds is added to that skill and to the allow-list in this ticket.
- The format of ADR 0038 and its checks do not change here (the `reports` part is ticket `03-pieces/03`); nothing is written under `services/titration/playbooks/`. The native playbooks are untouched.
- No clinical rows and no result of a calculation are ever in a file of the package: code, definitions and text only. No protected health information in logs; log ids, paths and sizes.
- The web never writes a file; pages never call HTTP (a store and `services/` do); types come from `openapi.gen.ts` (generated). Only `@helios/ui` parts; tokens, not hex; no modal, no card, no overflow menu for the one action.
- Vocabulary of AGENTS.md rule 9 in every text a person or the Assistant reads: Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping" ("Download" and "Source" are the words on screen; never "export").
- Everything stored is wiped on deploy: no migration of older content beyond the schema change itself.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A pull request opened by the product, or anything that reaches the repository: Download plus a pull request by hand (pending row 296).
- Source and Download for a native playbook of the catalog, or from the Playbooks page: only a draft and the Conversation's playbook after Publish.
- Editing a file under Source; uploading a playbook file.
- Working out the requirements (`05-about-and-publish/01`) and storing the published playbook (`05-about-and-publish/03`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: in `services/titration/Titration.Tests/Playbooks/`, tests named `PlaybookPackage…` for the list, the file, the zip (entries equal the list) and acceptance statement 7; tool tests in `services/mcp/Titration.Mcp.Tests/`; web tests for Source and Download beside the studio panel's.
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/mcp check` and `test`, `pnpm --filter @titration/assistant check` and `test`, `pnpm --filter @titration/web check` and `test` (the boundary test included) are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
