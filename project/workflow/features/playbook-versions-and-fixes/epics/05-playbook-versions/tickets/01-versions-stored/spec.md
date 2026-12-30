# Ticket 01 · Versions stored, the draft stays editable

Feature: `playbook-versions-and-fixes` · Epic: `05-playbook-versions` · Size: L · Depends on: `01-design/01-fold-boards`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 20) and `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (decisions 1, 2, 5, 7, 9; "What was found")
- `docs/decisions/0038-playbooks-as-files-in-titration.md`
- `services/titration/Titration.Application/Playbooks/Drafts/`: `PublishPlaybookDraft/PublishPlaybookDraftHandler.cs`, `PlaybookDraftReads.cs` (`BeingMade`), `DraftGuideChanges.cs`, `ConversationDraftPieces.cs`, `PlaybookDraftDtos.cs`, `PlaybookDraftRejections.cs`, `PublishGates.cs`, `PlaybookFiles/PlaybookPackageBuilder.cs`, `PlaybookFiles/PlaybookPackages.cs`, `IPlaybookDraftReader.cs`, `IPlaybookDraftWriter.cs`
- `services/titration/Titration.Infrastructure/Playbooks/`: `NpgsqlPlaybookDraftWriter.cs` (every write guarded by `status = 'draft'`), `NpgsqlPlaybookDraftReader.cs`, `NpgsqlPublishedPlaybookFiles.cs`, `OrganizationPlaybookCatalog.cs`
- `services/titration/Titration.Infrastructure/Database/Migrations/051_playbook_drafts.sql` and `054_playbook_draft_publication.sql` (the highest number today is 054)
- `services/titration/Titration.Api/Playbooks/PlaybookDraftsEndpoints.cs`; tests `Titration.Tests/Playbooks/PublishPlaybookDraftTests.cs`, `PlaybookDraft*Tests.cs`, `PlaybookDraftsOpenApiTests.cs`, `PlaybookPackageFilesTests.cs`, `OrganizationPlaybookCatalogTests.cs`
- How an analysis has versions: `Titration.Domain/Analyses/Pages/PageAnalysis.cs` (`Version`, `Revision`), `PageAnalysisVersion.cs`, `Titration.Api/Analyses/TurnIdHeader.cs` (a write of another turn makes the next version; a write of the same turn changes the newest one)

## Requirement

A playbook made here has versions. This ticket extends the existing draft model (`playbook_drafts`, its reader, writer and handlers); it adds no second model of a playbook. No user interface.

**Stored.** Migration `055_playbook_versions.sql` (nothing older is migrated; everything stored is wiped on a deploy):

- `playbook_versions` (key `organization_id, draft_id, version`, cascade from `playbook_drafts`): `published_at`, `what_changed`, the About as it was (`name`, `purpose`, `topic`, `questions`), the Guide as it was (`guide` jsonb) and `pieces` jsonb, one entry per analysis or report piece with `kind`, `id`, `name`, the piece's own `version` at that moment (an analysis: its whole number as text, "3"; a report: its dotted number) and whatever is needed to tell later that the piece changed inside the same version (its `revision`, or a hash of what the builder packages for it).
- `playbook_version_files` (key `organization_id, draft_id, version, path`): the package of that version, the files `PlaybookPackageBuilder` made, whole.
- `playbook_publications` (key `organization_id, draft_id, at`): `version`, `installed`, `missing_count`; one row per publish, the first included.
- `playbook_drafts` gains `what_changed text not null default ''`. Its `playbook_id`, `version` and `published_at` keep their names and now mean the version people get (the one in the catalog) and when it became that.

`playbook_draft_files` goes back to holding only what the draft writes (the working notes): Publish no longer replaces it. The catalog (`NpgsqlPublishedPlaybookFiles`) reads the files of `playbook_versions` for the draft's `version`.

**Publish stores a version.** The first Publish (handler `PublishPlaybookDraft`, same gates, same answer, same take-back when the install fails) stores version `1.0.0` with `what_changed` "First published", its package, its pieces and one publication row, in the same step that marks the draft `published`. Taking the publish back removes them. Until ticket 02, a second `POST /playbook-drafts/{id}/publish` still answers 409 `draft_published`.

**The draft stays editable.** `status` `published` now means "has at least one stored version". Every write that answered 409 `draft_published` works on a published draft exactly as on one being made: `POST …/pieces`, `DELETE …/pieces/{kind}/{pieceId}`, `PUT …/guide`, `POST …/guide/questions/{questionId}/answer`, `PUT …/working-notes`, `PATCH …/about`. An analysis or a report born in the conversation of a published draft is a piece from the start (`ConversationDraftPieces.AddBorn`, `StudioFor`, `AddBornReport` stop skipping a published draft). `draft_published` stays for one route only, `DELETE /playbook-drafts/{id}`: a published playbook is not discarded. `GET /playbook-drafts` still lists only drafts never published, and delete-by-conversation still leaves a published one.

The playbook id is fixed at the first publish: `PlaybookPackageBuilder` uses the draft's `playbookId` once it has one, so a later change of name changes the name only (the view prefix and the stored query urls stay). `GET …/files`, `…/files/{**path}` and `…/download` of a published draft answer the working draft built now, as for a draft being made; `playbook.json` carries `nextVersion` when something differs and `newestVersion` otherwise.

**What differs.** The working draft differs from the newest stored version when any of these holds, and each is one entry of `changes`:

| `part` | `change` | When |
|---|---|---|
| `analysis`, `report` | `added` | a piece of the draft that the stored version does not hold |
| `analysis`, `report` | `removed` | a piece of the stored version the draft no longer holds |
| `analysis`, `report` | `changed` | its page, a calculation or its text was written since: another version number, or a write inside the same version |
| `guide` | `changed` | the Guide's entries or question states are other than stored (Changed marks and turn ids do not count) |
| `about` | `changed` | name, purpose, topic or questions are other than stored |
| `notes` | `changed` | the working notes are other than the stored `working-notes.md` |

Writing a value back to what the stored version holds makes the entry go. It is worked out from titration's own database on every read; it never asks HFS.

**Reads.** `PlaybookDraftDto` gains (camelCase in JSON, all present on every route that answers a draft):

| Field | Meaning |
|---|---|
| `installedVersion` | The version in `installed_playbooks` for its `playbookId`; null when none or never published |
| `newestVersion` | The highest stored version; null when never published |
| `nextVersion` | `1.0.0` when never published, else the newest stored with its minor number raised by one (`1.1.0`, `1.2.0`, … `1.10.0`) |
| `unpublishedChanges` | false when never published; else whether `changes` is not empty |
| `changes` | `[{ part, id, name, change }]`, pieces in strip order, then `guide`, `about`, `notes`; `id` and `name` null for those three; empty when never published |
| `whatChanged` | "" when `unpublishedChanges` is false; else the line written with the route below; else the derived line |
| piece `version` | The piece's own newest version as text; null for the Guide and for a report with no text yet |
| piece `publishedVersion` | The version of that piece packaged in the version people get (`version` of the draft); null when it is not in it |
| piece `changed` | Whether `changes` holds it |

`version`, `playbookId` and `publishedAt` keep their meaning. If `04-studio-clarity/04-draft-versions` already added a version field to a piece, keep its name and add the other two beside it; say so in the report.

The derived line: one change gives "Changed <name>", "Added <name>", "Removed <name>", "Changed the Guide", "Changed About" or "Changed the working notes"; several are joined with " · " in the order of `changes`, and when that is over 120 characters the line is "<N> changes".

New routes, one handler each (`ListPlaybookVersions`, `GetPlaybookVersion`, `GetPlaybookVersionGuide`, `ListPlaybookVersionFiles`, `ReadPlaybookVersionFile`, `WritePlaybookWhatChanged`), all 404 `draft_not_found` first:

- `GET /playbook-drafts/{id}/versions` → `{ items, publications }`. `items`, newest first: `{ version, at, whatChanged, notPublished, published, installed, pieces: [{ kind, id, name, version }] }`. When `unpublishedChanges` is true the first item is the next version: `version` = `nextVersion`, `notPublished` true, `at` the moment of the last change, `whatChanged` as the draft's, `pieces` as the draft's. A stored version has `at` = when it was first published, `published` true for the one people get and `installed` true for `installedVersion`. `publications`, oldest first: `{ version, at, installed, missingCount }`. A draft never published answers both empty.
- `GET /playbook-drafts/{id}/versions/{version}` → the item of a stored version plus `name`, `purpose`, `topic`, `questions` and `requirements: [{ label, neededFor }]` (from its `requirements.json`). 404 `version_not_found` for any other value, the not published one included.
- `GET …/versions/{version}/guide` → `PlaybookDraftGuideDto` of the stored Guide, nothing marked `changed`.
- `GET …/versions/{version}/files` and `…/files/{**path}` → the DTOs of the draft's file routes, from the stored package; 404 `file_not_found`.
- `PUT /playbook-drafts/{id}/what-changed` with `{ "text" }` → 200 `{ "whatChanged" }`. 400 `invalid_body` for a blank text or one over 120 characters, 409 `not_published` for a draft never published. A publish that stores a version clears it.

## Acceptance

1. A ready draft published once: `GET /playbook-drafts/{id}` answers `status` `published`, `version`, `newestVersion` and `installedVersion` `1.0.0`, `nextVersion` `1.1.0`, `unpublishedChanges` false, `changes` empty, `whatChanged` ""; its analysis piece has `version` equal to `publishedVersion` and `changed` false.
2. `GET …/versions` then answers one item (`1.0.0`, "First published", `published` and `installed` true, `notPublished` false) and one publication.
3. On that draft, each of: a page write of its analysis with a new turn id, a Guide write that changes an entry, a `PATCH …/about`, a `PUT …/working-notes`, adding and removing a piece answers 200 (never `draft_published`) and adds its entry to `changes`; writing the old value back takes it out.
4. After the analysis changed: `unpublishedChanges` true, the piece `changed` true with `version` higher than `publishedVersion`, `whatChanged` "Changed <its name>"; `…/versions` lists `1.1.0` first with `notPublished` true; `GET /playbooks/{playbookId}/analyses/{name}/page` still answers the page as published and `GET /playbooks/installed` version `1.0.0`.
5. `PUT …/what-changed` replaces the derived line in the draft and in the first item of `…/versions`; on a draft never published it answers 409 `not_published`.
6. `GET …/versions/1.0.0`, its `/guide`, `/files` and one file answer what was published, unchanged by later writes; `…/versions/9.9.9` answers 404 `version_not_found`.
7. An analysis made in the conversation of a published draft (`POST /analyses/pages` with its `conversationId`) is a piece of it at once, with `changes` holding it as `added`.
8. `DELETE /playbook-drafts/{id}` of a published draft answers 409 `draft_published`; `GET /playbook-drafts` does not list it.
9. Renaming a published playbook in About keeps `playbookId`.

## Constraints

- Rule 20: the tests that assert `draft_published` on a write of a published draft (in `PlaybookDraftAboutTests`, `PlaybookDraftPiecesPersistenceTests`, `PlaybookDraftGuidePersistenceTests`, `PlaybookDraftsPersistenceTests`, `PlaybookPackageFilesTests`, `PlaybookDraftsOpenApiTests`) and "a published draft answers its files as published" are changed or deleted here; say which in the report. New tests guard: Organization scoping of every new route, the table of what differs, the version numbers, and that a stored version never changes.
- Version numbers are compared as numbers, never as text (`1.10.0` is after `1.9.0`).
- Rule 11: handlers in their own folders under `Playbooks/Drafts/`; SQL only in `Titration.Infrastructure`. Rule 12: one log line per new handler with the Organization, the draft, the playbook and the version; never a name, a Guide text or a file's content.
- The route descriptions in `PlaybookDraftsEndpoints.cs` say the new behaviour and no longer list `draft_published` where it is gone.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Publishing again, publishing a chosen version, moving the installation, `GET /playbooks/{id}` (ticket 02).
- The Assistant, the MCP tools, the web.
- Deleting a published playbook; migrating anything stored.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass or were changed under rule 20.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched and the tests changed or deleted.
