# Ticket 02 · Publish again, and publish a chosen version

Feature: `playbook-versions-and-fixes` · Epic: `05-playbook-versions` · Size: L · Depends on: `05-playbook-versions/01-versions-stored`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 20) and `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (decisions 2, 4, 5, 7, 8, 9)
- `../01-versions-stored/spec.md`: the tables, the fields and the routes this ticket relies on
- `docs/decisions/0038-playbooks-as-files-in-titration.md` (points 6, 7, 9; the table row "How it changes") and `0040-sql-calculations-kept-in-hfs.md`
- `services/titration/Titration.Application/Playbooks/Drafts/PublishPlaybookDraft/PublishPlaybookDraftHandler.cs`, and its history: `git log -3 --stat -- services/titration/Titration.Application/Playbooks/Drafts/PublishPlaybookDraft/` (commit `92d94019`, the race rule)
- `services/titration/Titration.Application/Playbooks/InstallPlaybook/InstallPlaybookHandler.cs` (refuses a second install, makes the views, puts the stored queries, records the row), `PlaybookQueries.cs`, `PlaybookTurns.cs`, `RemovePlaybook/RemovePlaybookHandler.cs`, `IInstalledPlaybookWriter.cs`, `GetPlaybook/GetPlaybookHandler.cs`, `PlaybookDtos.cs`
- `services/titration/Titration.Application/Analyses/CreateView/CreateViewForPlaybookHandler.cs` ("a held view is never replaced": an identical one is reused, a different one under the same name is `name-taken`)
- `services/titration/Titration.Infrastructure/Playbooks/OrganizationPlaybookCatalog.cs`, `NpgsqlPublishedPlaybookFiles.cs`, `NpgsqlInstalledPlaybookWriter.cs`
- Tests: `Titration.Tests/Playbooks/PublishPlaybookDraftTests.cs`, `PlaybookPublishing.cs`, `PlaybookInstallDoubles.cs`, `InstallPlaybookHandlerTests.cs`, `PlaybookCatalogEndpointTests.cs`, `PlaybooksOpenApiTests.cs`

## Requirement

Publishing a playbook made here again, and going back. It extends the handler `PublishPlaybookDraft`, the install model (`installed_playbooks`, `PlaybookQueries`, the view door) and the tables of ticket 01; nothing parallel.

**Publish changes** — `POST /playbook-drafts/{id}/publish` on a draft already published:

- Checks, in this order: 404 `draft_not_found`; 409 `nothing_to_publish` when `unpublishedChanges` is false; the gates of the first publish in their order (`no_analysis`, `no_guide`, `no_purpose`, `no_questions`, `open_questions`, `piece_does_not_run`, `name_taken`); 422 `playbook_files_invalid`.
- Then, as one step: the package the builder makes is stored as version `nextVersion` with the draft's `whatChanged` (the written line, else the derived one), its pieces and a publication row; the draft's `version` and `publishedAt` move to it, so the catalog entry is that version; the Organization's installation moves to it. The written line is cleared.
- Answers `PublishedPlaybookDto` with the new `version`, `installed` and a new field `previousVersion` (what people got before; null on the first publish).
- `draft_published` is no longer answered by this route. The race rule of commit `92d94019` stays, renamed: of several publishes of the same draft sent at once, one stores the version and each other reads the draft again and answers 409 `nothing_to_publish`; none answers `name_taken`, none stores a second version or skips a number.

**Publish a chosen version** — new route `POST /playbook-drafts/{id}/versions/{version}/publish`, handler `PublishPlaybookVersion`:

- 404 `draft_not_found`, 404 `version_not_found` (not a stored version), 409 `version_already_published` (it is the version people get).
- The stored package of that version becomes the catalog entry again and the installation moves to it. No new version is stored, no number is used, `published_at` of the version stays, and the working draft (pieces, Guide, About, notes, the written line, `unpublishedChanges`, `nextVersion`) is untouched. The gates of the working draft are not read: the stored package passed them. One publication row is added.
- Answers `PublishedPlaybookDto` (`version` the chosen one, `previousVersion` the one before).

**Moving the installation** (both routes; decision 8). Verified today: Install pins `installed_playbooks.version`, makes the playbook's views under its prefix, keeps its SQL calculations as stored queries by url, and refuses `already-installed`; using a playbook copies page and calculations from the catalog entry and writes `origin_version` from the install row. So when the version moves, inside the Organization's `PlaybookTurns` turn:

- the data is checked fresh against the target version's requirements;
- each view of the target version is asked from the view door: an identical one is reused, a new name is made, and a different view under a name already held refuses the publish (`view-name-taken`);
- the stored queries of the target version are put (they replace the ones under the same url) and the urls only the version left behind had are removed;
- `installed_playbooks` gets the target `version` and a new `installed_at` (add the write to `IInstalledPlaybookWriter`);
- views only the version left behind read are left as they are, as Remove leaves them: analyses saved from it read them (decision 9). Saved analyses and reports are never rewritten.

`POST /playbooks/{id}/install` keeps refusing `already-installed`, and `DELETE /playbooks/{id}/install` works as today.

When the data does not meet a requirement of the target version:

- nothing of the playbook is installed (first publish, or the person removed it on Playbooks): as the first publish, it is published with `installed` false and `missing`;
- a version is installed: 409 `requirements_not_met`, nothing is published and people keep the installed version.

Data that cannot be checked answers 503 `requirements_unchecked`. **Any refusal or failure leaves everything as it was**: the version people get, the install row, its stored queries, no new version row, no publication row, the working draft and its written line; views this publish made are removed through the door. From then on, `GET /playbooks/{id}`, `/guide`, `/analyses/{name}/page`, `/reports/{name}`, `GET /playbooks/installed` and `POST /analyses/pages` with `origin.kind` `playbook` answer the version people get, and `origin_version` of a new copy is that version.

**Playbooks names the conversation.** `PlaybookDto` (`GET /playbooks/{id}`) gains `conversationId` and `draftId`: the conversation and draft of a playbook this Organization made, both null for a playbook Helios ships. `PlaybookSummaryDto` is unchanged.

**The record.** Add a dated amendment to ADR 0038: an Organization-made playbook has versions kept in titration's database, one published at a time, minor number raised per version, the installation follows the published version, an earlier version can be published again; its table row "How it changes" stops saying "not designed".

## Acceptance

1. Published once, analysis changed: `POST …/publish` answers 200 with `version` `1.1.0`, `installed` true, `previousVersion` `1.0.0`; the draft answers `version`, `newestVersion`, `installedVersion` `1.1.0`, `nextVersion` `1.2.0`, `unpublishedChanges` false; `…/versions` lists `1.1.0` (published, installed) then `1.0.0` (neither), and two publications.
2. `GET /playbooks/installed` and `GET /playbooks/{id}/guide` answer `1.1.0`; the playbook's page is the changed one; an analysis copied from it afterwards has `origin` version `1.1.0`, and one copied before still reads its own page and says `1.0.0`.
3. A second `POST …/publish` with nothing changed answers 409 `nothing_to_publish`; several sent at once after one change store one version and the others answer `nothing_to_publish`.
4. `POST …/versions/1.0.0/publish` answers 200 with `version` `1.0.0`, `previousVersion` `1.1.0`; the draft answers `version` and `installedVersion` `1.0.0`, `newestVersion` `1.1.0`, `nextVersion` `1.2.0`, `unpublishedChanges` false; the catalog page is the first one again; `…/versions` still lists both and no third.
5. `POST …/versions/1.0.0/publish` again answers 409 `version_already_published`; `…/versions/9.9.9/publish` 404 `version_not_found`.
6. A change published after going back is `1.2.0`.
7. A gate that holds (an open question, an empty purpose) refuses Publish changes with its code and people keep the version they had.
8. An install step that fails after the views (the double of `PlaybookInstallDoubles`) on a publish again leaves `GET /playbooks/installed` at the earlier version with its stored queries, no new version, `unpublishedChanges` still true and the written line kept; data missing a requirement of the new version answers 409 `requirements_not_met` the same way.
9. `GET /playbooks/{id}` of the playbook answers its `conversationId` and `draftId`; a playbook Helios ships answers both null.
10. Another Organization gets 404 on both publish routes.

## Constraints

- Rule 20: `PublishPlaybookDraftTests.Publishes_sent_at_once_make_one_playbook_and_the_others_answer_draft_published_as_a_later_one_does` and every other test that expects `draft_published` from publish are rewritten to the rules above; say which in the report. New tests guard acceptance 3, 4, 8 and 10: they are data rules and Organization scoping.
- Rule 11: `PublishPlaybookVersion` is its own handler; the move of an installation is shared by both, not written twice, and reuses the view and query steps of `InstallPlaybookHandler` (extract them, do not copy them).
- Rule 12: the `playbook_drafts.publish` log line carries the real version, the previous one and the outcome; add `nothing_to_publish`, `version_not_found`, `version_already_published` and `requirements_not_met` to the routine refusals.
- New codes live in `PlaybookDraftRejections` with one plain sentence each that ends "Nothing was published." where that is true.
- The route descriptions and `PlaybooksOpenApiTests` / `PlaybookDraftsOpenApiTests` follow.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- "Update available" for playbooks Helios ships, and a second installed version side by side.
- Deleting a version or a playbook; replacing a held view.
- The Assistant, the MCP tools, the web.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass or were changed under rule 20.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched and the tests changed or deleted.
