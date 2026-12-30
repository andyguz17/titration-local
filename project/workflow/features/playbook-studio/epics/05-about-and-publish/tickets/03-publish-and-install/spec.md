# Ticket 03 · Publish, installed in the same step

Feature: `playbook-studio` · Epic: `05-about-and-publish` · Size: L · Depends on: `04-guide-and-source/02-guide-store-and-tools`, `05-about-and-publish/01-derived-requirements`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` and the workflow brief `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decisions 1, 4, 8 and 9, Givens)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md` for the services; `.agents/skills/ui/SKILL.md` for `apps/web`
- `docs/design/modules/12-playbooks/brief.md` ("Walkthrough and why", "Patterns fixed here", Decision log)
- Artboards, in `docs/design/mockups/conversation-first/project/` (after epic 01 folds them; until then the proposal boards in `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/proposal/project/`): `Main.dc.html` (Publish off), `About-Ready.dc.html`, `Published.dc.html`, `Publish-Failed.dc.html`, `Piece-Broken.dc.html`, `Playbooks-Draft.dc.html`, `Studio-About.dc.html`
- `docs/decisions/0038-playbooks-as-files-in-titration.md` (the table Native / Organization-made, points 6 and 7; amended by this feature), `docs/decisions/0040-sql-calculations-kept-in-hfs.md` (point 7), `docs/decisions/0037-views-made-by-the-assistant.md` (the one door a view is written through)
- The catalog and Install: `services/titration/Titration.Application/Playbooks/` (`IPlaybookCatalog.cs`, `Playbook.cs`, `PlaybookDtos.cs`, `PlaybookState.cs`, `PlaybookRejections.cs`, `PlaybookTurns.cs`, `InstallPlaybook/InstallPlaybookHandler.cs`, `InstallPlaybook/PlaybookQueries.cs`, `RemovePlaybook/`, `ListPlaybooks/`, `GetPlaybook/`, `GetPlaybookGuide/`, `ReadPlaybookPage/`, `ListInstalledPlaybooks/`, `ListReferencePages/`), `services/titration/Titration.Infrastructure/Playbooks/` (`PlaybookCatalog.cs`, `PlaybookCatalogStartup.cs`, `PlaybookFormat.cs`, `PlaybookRules.cs`, `NpgsqlInstalledPlaybookWriter.cs`), `services/titration/Titration.Api/Playbooks/PlaybooksEndpoints.cs`, `services/titration/README.md` ("Playbooks"), `services/titration/Titration.Tests/Playbooks/` (`InstallPlaybookHandlerTests.cs`, `PlaybookCatalogEndpointTests.cs`, `PlaybookInstallDoubles.cs`)
- The draft store (`02-studio-and-draft/01-draft-store`), the Guide and its open questions (`04-guide-and-source/02-guide-store-and-tools`), the draft's files (`04-guide-and-source/04-working-notes-source-download`), the requirements (`05-about-and-publish/01-derived-requirements`)
- `services/assistant/README.md`, `services/assistant/src/conversation/infrastructure/` (`system-prompt.ts`, `installed-playbooks.ts`, `item-sources.ts`) and the studio state in the turn context from `02-studio-and-draft/02-assistant-tools-and-context`
- `apps/web/README.md`; the studio panel, its header, the line under the composer and the conversation lines from `02-studio-and-draft/03-studio-mode-in-conversation`; the bin from `02-studio-and-draft/05-discard`; the Draft row from `02-studio-and-draft/04-drafts-in-playbooks`; the About view from ticket `02-about-view`; `apps/web/src/pages/playbooks/` (`PlaybooksPage.tsx`, `PlaybookDetail.tsx`, `rows.ts`), `apps/web/src/pages/conversation/` (`StartPlaybooks.tsx`, `SaveFailure.tsx`, `ArtifactPanelParts.tsx`), `apps/web/src/stores/` (`playbooks.ts`, `installed-playbooks.ts`), `apps/web/src/shell/` (`PlaybooksInstall.test.tsx`, `savedVersionLines.ts` for how a line of the Conversation is placed)

## Requirement

### The gates

A draft can be published when, in this order: it holds at least one analysis (`no_analysis`); its Guide has been drafted (`no_guide`; the `drafted` flag of `GET /playbook-drafts/{id}/guide`, from `04-guide-and-source/02`); the Guide has no open question (`open_questions`); every analysis among its pieces runs on this Organization's data (`piece_does_not_run`); its name is not the name, nor makes the id, of a playbook already in the Organization's catalog, native or its own (`name_taken`). An analysis runs when every one of its calculations, asked now with its default choices, ends well and its page passes the page check the service already has; it is the same answer the draft's JSON gives per piece as `runs` (`03-pieces/02-analysis-as-piece`), from one place.

`GET /playbook-drafts/{id}/publish-checks` (operation `GetPlaybookDraftPublishChecks`) answers 200 `{ "ready": true|false, "blocks": [ { "code": "no_analysis" | "no_guide" | "open_questions" | "piece_does_not_run" | "name_taken", "count": <open questions, for open_questions>, "pieceId": <the analysis, for piece_does_not_run> } ] }` with every gate that holds, one entry per piece that does not run. It changes nothing.

### Publishing

`POST /playbook-drafts/{id}/publish` (operation `PublishPlaybookDraft`; use case `PublishPlaybookDraft`, under `Titration.Application/Playbooks/Drafts/`), no body, scoped by `X-Organization-Id`:

1. Checks the gates again. The first that holds answers 409 with that stable code (`ErrorDto`), and nothing is published or changed.
2. Otherwise the playbook is the package the one builder of `04-guide-and-source/04-working-notes-source-download` makes for the draft, the same one Download gives: the native format in full, with version `1.0.0`, an id made from the name in kebab case, the name, purpose, topic and questions of About, the Organization's shown name as who made it, the requirements of ticket 01, and its views under the playbook's prefix (`views/<id in snake case>_<view>.json`, with the calculations reading those names). Publish calls that builder and builds nothing of its own. The package is stored in titration's database for this Organization (workflow brief, Givens; ADR 0038 as amended) and is read from then on with the same format reader as a native playbook, every rule included. A package the reader rejects answers 422 `playbook_files_invalid` with the rule in the log, and nothing is published.
3. **Installed in the same step**, through the existing install path and under the same turn-taking as Install and Remove (`PlaybookTurns`): the fresh requirements check; the playbook's own views through the one door, under their prefixed names, as for a native playbook (the views the Assistant made for the draft's analyses stay as they are and are not touched); the SQL calculations kept in HFS as ADR 0040 point 7 says; the row in `installed_playbooks` with version `1.0.0`.
4. The draft's status becomes `published`. `GET /playbook-drafts/{id}` and `GET /conversations/{conversationId}/playbook-draft` keep answering it, now also with `playbookId`, `version` ("1.0.0") and `publishedAt` beside the fields the draft store already gives; `GET /playbook-drafts` (the list of drafts) no longer lists it.
5. The answer is 200 `{ "playbookId", "version": "1.0.0", "installed": true }`.
6. **A requirement the Organization's data does not meet**: the playbook is published and not installed. 200 `{ "playbookId", "version": "1.0.0", "installed": false, "missing": [ { "label", "note" } ] }`; no view is made, nothing is kept in HFS, no install row is written; the catalog shows it with its things missing, as it does for any playbook, and Install works later as for any playbook.
7. **Everything else that goes wrong** publishes nothing: data that could not be checked (503 `requirements_unchecked`), a view or a kept calculation that could not be made (the install path's own failures), the store not answering. The draft stays a draft exactly as it was, whatever the install made is removed as a failed Install removes it, and pressing again is safe. Two publishes of the same draft sent at once end in one playbook; the second answers as an already published draft does: 409 `draft_published`.
8. A draft of another Organization or one that does not exist answers 404 `draft_not_found`, on publish and on `publish-checks`.

### The catalog

`IPlaybookCatalog` answers per Organization: the native playbooks, the same for everyone, plus the playbooks that Organization published. Every reader of the catalog follows: `GET /playbooks` (also with `fresh=true`), `GET /playbooks/{id}`, `GET /playbooks/installed`, `GET /playbooks/{id}/guide`, `GET /playbooks/{id}/analyses/{name}/page`, `GET /playbooks/reference-pages`, `POST` and `DELETE /playbooks/{id}/install`, the copy of a page when a playbook is used, and the MCP tools that read them. Another Organization does not see the playbook anywhere: it is absent from its lists and its id answers 404 `playbook-not-found` on every one of those routes. A published playbook's `madeBy` is the Organization's shown name and its `topic` is the one the draft has (it may be empty; the row and the detail then leave the topic and its separator out). Remove (`DELETE /playbooks/{id}/install`) works on it as on any playbook and leaves it in the catalog as ready to install. Nothing deletes a published playbook in this feature.

### The Assistant

Publish starts no turn of the Assistant: the product writes the line and the link in the conversation (below). On the next turn, and every one after, the turn context no longer says the conversation is in the studio, and the playbook is named among the installed ones as any installed playbook is (when it was installed). The system prompt stays identical on every turn. How and whether the Assistant speaks of the publish is its judgement.

### The web

- **The Publish button** in the studio panel's header follows `publish-checks`, read when the draft opens and again after every turn of the conversation that ends and after every save in About. While a gate holds it is disabled and its title says the first reason: "The playbook has no analysis yet"; "The Guide is not written yet"; "1 question for you is still open in the Guide" / "N questions for you are still open in the Guide"; "An analysis no longer runs"; "Another playbook already has this name" (derived wordings, in the board's words). With no gate it is enabled with no title.
- **Pressing Publish** sends the publish once; while it runs the button is disabled and reads "Publishing…" (derived wording), and the bin is disabled. No dialog asks anything.
- **Published and installed** (`Published.dc.html`):
  - the line under the composer ("You are making a playbook. Nothing is published until you choose Publish.") is gone;
  - the conversation shows the line "Published for <Organization> and installed · version 1.0.0" (for example "Published for Northgate Health and installed · version 1.0.0"), placed after the last turn that started at or before `publishedAt`, with the link "See it in Playbooks" to `/playbooks/<playbookId>`; it is read from the draft, so it is there after a reload;
  - the panel's subtitle reads "Playbook · version 1.0.0 · published for <Organization>"; where Publish was, the word "Installed" shows, not a button that does anything; the bin is not there; Close and the tabs stay, Try it still disabled;
  - About shows the same fields, none editable, and no "Add a question" (derived: `Published.dc.html` still draws it and is corrected by `01-design-to-repo/01-boards-brief-pending`); Page and Source keep showing the pieces and the files;
  - the Playbooks page lists the playbook once, tagged "Installed", counted under Installed and no longer under Drafts; its detail is the detail of any installed playbook, with Remove and its questions; Start shows its questions as it does for any installed playbook.
- **Published, not installed** (`installed` false): the line reads "Published for <Organization> · version 1.0.0 · not installed: your data is missing 1 thing" ("N things" for more; derived wording, in the words the Playbooks page uses), with "See it in Playbooks"; the panel shows "Not installed" where Publish was (derived); the Playbooks page tags it "1 thing missing" as any playbook.
- **Publish refused by a gate at the press** (a 409 with one of the five codes, when the state changed since the last read): the checks are read again and the button shows the reason as above; no failure note.
- **Publish fails for another reason** (`Publish-Failed.dc.html`): under the header, in every view, the note "Could not publish" / "Nothing was published. The draft is as you left it." with the button "Try again", announced as an alert. The draft is still a draft: the line under the composer, the subtitle "Playbook · draft, not published", Publish and the bin are as before. "Try again" publishes again; the note goes at that press.
- **A piece that no longer runs** (`Piece-Broken.dc.html`): on that analysis, shown as a piece, above its page: "This analysis no longer runs" / "The data it reads has changed since the draft was made. Ask the Assistant to fix it. Publish stays off until every piece runs." About shows the note, in the shape of ticket 02's: "Publish is off: an analysis no longer runs" / "Ask the Assistant to fix it. Publish stays off until every piece runs." with the link "Go to the analysis", which shows that piece (`?playbook=<draftId>&piece=<pieceId>`; derived wording). The piece's own note follows the piece's `runs`; the About note and the button follow `publish-checks`. It goes when the checks say the piece runs again.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a draft with no analysis, when `POST /playbook-drafts/{id}/publish` is sent, then 409 `no_analysis`; `publish-checks` answers `ready` false with that block; the draft's status is `draft`.
2. Given a draft with an analysis whose Guide was never drafted, then publish answers 409 `no_guide`, `publish-checks` holds that block and the Publish button's title reads "The Guide is not written yet". Given a draft with an analysis and an open question in the Guide, then publish answers 409 `open_questions`, the Publish button is disabled and its title reads "1 question for you is still open in the Guide" (or the plural).
3. Given a draft with an analysis one of whose calculations fails, then publish answers 409 `piece_does_not_run`, `publish-checks` names the piece, the piece shows "This analysis no longer runs" with its body, and Publish is disabled.
4. Given a draft whose name is a native playbook's, then publish answers 409 `name_taken` and nothing is published.
5. Given a draft with an analysis, no open question and every piece running, when Publish is pressed, then the publish answers 200 with `playbookId`, `version` "1.0.0" and `installed` true; the conversation shows "Published for Northgate Health and installed · version 1.0.0" with "See it in Playbooks"; the line under the composer is gone; the subtitle reads "Playbook · version 1.0.0 · published for Northgate Health"; "Installed" shows where Publish was; there is no bin. All of it holds after a reload.
6. Given that publish, then `GET /playbooks` lists the playbook by its name with `state` `installed`, `version` "1.0.0" and `madeBy` "Northgate Health"; `GET /playbooks/installed` contains it with its questions; `GET /playbooks/{id}/guide` answers its Guide and its analyses, and `GET /playbooks/{id}/analyses/{name}/page` the page; `GET /playbook-drafts` no longer lists the draft and `GET /playbook-drafts/{id}` answers `status` `published` with `playbookId`, `version` and `publishedAt`.
7. Given another Organization, then its `GET /playbooks` and `GET /playbooks/installed` do not hold the playbook and `GET /playbooks/{id}` answers 404.
8. Given the publish, then the Organization's views hold the playbook's own, each named with the playbook's prefix (its id in snake case), the views the analyses read before are still there unchanged, and HFS holds one stored query per SQL calculation of the playbook under `http://titration.helios/playbooks/{id}/analyses/{analysis}/calculations/{calculation}`.
9. Given `DELETE /playbooks/{id}/install`, then the playbook is `ready` in the catalog and can be installed again with `POST /playbooks/{id}/install`.
10. Given the Organization's data does not meet a requirement (tests), then publish answers 200 with `installed` false and the missing ones, the catalog lists it as `missing`, no install row is written, and the conversation line reads "Published for … · version 1.0.0 · not installed: your data is missing 1 thing".
11. Given the publish answers 500 or does not answer, then the note "Could not publish" / "Nothing was published. The draft is as you left it." shows with "Try again", the draft is unchanged, and "Try again" that works shows the published form with the note gone.
12. Given the install part fails after views were made (tests), then nothing is published, the views this publish made are removed, the kept calculations are removed and the draft is a draft.
13. Given a published draft, then a turn's context does not say studio and names the playbook among the installed ones (the assistant's tests); a second `POST …/publish` answers 409 `draft_published`.
14. The Playbooks page shows the playbook once, tagged "Installed", not under Drafts; the OpenAPI document lists `PublishPlaybookDraft` and `GetPlaybookDraftPublishChecks`.

## Constraints

- One install path: Publish installs through what `InstallPlaybook` already does, unchanged, not a copy of it. One format reader: a published playbook is read by `PlaybookFormat` with every rule, the view-name prefix included. One package builder: the one of `04-guide-and-source/04`; what Publish stores is byte for byte what Download gives at that moment, with the version set.
- Decision 1 of the workflow brief: a playbook is always published for this Organization; nothing on screen or in the route offers another audience. Organization scoping on every query that reads or writes a published playbook; tests guard it (rule 20).
- Everything stored is wiped on deploy: no migration of older content; a new table gets its own migration only.
- ADR 0038 is amended in the feature's pull request for where an Organization-made playbook lives (ticket `01-design-to-repo/01-boards-brief-pending`); this ticket's code must agree with that amendment and updates `services/titration/README.md` ("Playbooks") for the new routes and the catalog per Organization.
- The web calls the service only through its stores; generated types are regenerated from the OpenAPI document. UI: no modal, no card, confirmation and failure in place, only `@helios/ui` parts, tokens not hex. Texts marked "derived" are the only ones no board draws.
- How the Assistant words anything after Publish is its judgement; this ticket decides tools, data and context only.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping".
- Logs: one line per publish with the Organization, the draft id, the playbook id, the version, the outcome (`published_installed`, `published_not_installed`, or the refusal code) and the duration; never the name, the Guide, a question or anything read from the data.
- Tests the validation runs by name: service tests in classes whose names start with `PublishPlaybookDraft` and `OrganizationPlaybookCatalog` in `services/titration/Titration.Tests/Playbooks/`; `apps/web/src/shell/PlaybookStudioPublish.test.tsx` with tests titled "disables Publish and says one question is still open", "disables Publish while an analysis does not run and shows the note on the piece", "disables Publish while the playbook has no analysis", "disables Publish while the Guide is not written yet", "shows the published form after Publish", "says published and not installed when the data is missing something", "shows Could not publish and keeps the draft after a failure", "publishes again from Try again and clears the note", "reads the checks again after a refusal by a gate"; in `services/assistant`, a test titled "says nothing of the studio once the draft is published".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `ROADMAP.md`, the feature brief's status and the module README: the committer's at the end of the feature.
- Try it (its tab stays disabled), a second version, updating, editing or deleting a published playbook, publishing for another Organization.
- A pull request opened by the product; Download is `04-guide-and-source/04`.
- A turn of the Assistant started by Publish.
- Building the package: `04-guide-and-source/04` owns the builder; a rule it breaks is fixed there.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/assistant check` and `test`, `pnpm --filter @titration/web check` and `test` (the boundary test included) are green.
- The OpenAPI document is updated for the routes this ticket adds and the web's generated types are regenerated from it.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
