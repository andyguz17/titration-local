# Epic 05 · Versions of a playbook made here

Feature: `playbook-versions-and-fixes` · Status: see `state.json`

## Goal

A playbook an Organization made keeps living in its conversation after Publish. A change asked for later makes the next version, not published yet; one selector under the header says which version is shown, whether it is not published or installed, what changed, and which version people get. Publish changes stores the next version (1.1.0, 1.2.0…) and moves the Organization's installation to it in the same step. Choosing an earlier version in the selector and publishing it makes that one the installed version again, and the newer one stays in the list. Only one version is published at a time. The Assistant knows it is working on a published playbook and publishes when asked. From Playbooks, a playbook made here is reopened with "Open in the studio".

## Why this is one testable unit

It is one walk on one playbook: publish it, change a piece, read the selector, publish the change, go back to the first version, and reopen it from Playbooks. Every step also answers through titration's routes (`/playbook-drafts/{id}`, `/versions`, `/publish`, `/playbooks/{id}`, `/playbooks/installed`), so a browser and `curl` are enough.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-versions-and-fixes up
```

Open: `http://localhost:5774`. Ready when: the home page shows its composer.

## Scenarios

### S1 · The conversation stays the studio

- Given: a draft with an analysis that runs, a written Guide, a purpose and one question
- When: they press Publish
- Then: the conversation shows "Published for Northgate Health and installed · version 1.0.0"; the panel stays open with its tabs; under the header the selector reads "People get this version", "Version 1.0.0", the tag "Installed" and "First published"; the header has no "Installed" tag, no Publish button and no bin

### S2 · A change makes the next version

- Given: the published playbook of S1
- When: they ask the Assistant to change its analysis and the turn ends
- Then: the subtitle reads "Playbook · version 1.0.0 published · 1 change not published" (or the count it has); the selector reads "People get version 1.0.0", "Version 1.1.0", "Not published" and a line of what changed; the button reads "Publish changes"; under the composer: "You are changing a published playbook. People keep version 1.0.0 until you choose Publish changes."; `GET /playbooks/installed` still answers version 1.0.0

### S3 · Publish changes

- Given: S2
- When: they press "Publish changes"
- Then: a second line "Published for Northgate Health and installed · version 1.1.0" is in the conversation; the selector reads "People get this version", "Version 1.1.0", "Installed"; opened, it lists 1.1.0 (Installed) and 1.0.0 ("First published"); `GET /playbooks/installed` answers 1.1.0 and a new conversation that uses the playbook gets the changed analysis

### S4 · Going back

- Given: S3
- When: they choose Version 1.0.0 in the selector, then press "Publish this version"
- Then: while 1.0.0 is shown the pieces are read-only, the line offers "Back to version 1.1.0" and reads "People get version 1.1.0"; after the press the selector shows 1.0.0 as "Installed", 1.1.0 is still listed, no version 1.2.0 exists, and `GET /playbooks/installed` answers 1.0.0

### S5 · The Assistant publishes when asked

- Given: a published playbook with a change not published
- When: they ask the Assistant to publish it and the turn ends
- Then: the conversation shows the line "Published for Northgate Health and installed · version X" for the next number, and `GET /playbook-drafts/{id}` answers that version with `unpublishedChanges` false

### S6 · Open in the studio

- Given: Playbooks, the detail of the playbook made here, and the detail of a playbook Helios ships
- When: they press "Open in the studio" on the first
- Then: its conversation opens with the studio on the right; the playbook Helios ships has no such button

### S7 · A publish that does not work

- Given: a published playbook with a change, and a publish that fails (for example titration cannot reach the data)
- When: they press "Publish changes"
- Then: "Could not publish" shows under the header with "Try again"; the selector still says people get the earlier version, and `GET /playbooks/installed` answers it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-versions-stored` | L | `01-design/01-fold-boards` | titration: versions stored per publish, the working draft editable after Publish, what differs, the reads |
| `02-publish-again-and-choose` | L | `01-versions-stored` | titration: Publish stores the next version and moves the installation; publish a chosen version; `GET /playbooks/{id}` names the conversation |
| `03-assistant-published-playbook` | L | `02-publish-again-and-choose` | assistant + mcp: the published playbook in the turn context, the publish tool, the "what changed" tool, the skill |
| `04-studio-selector` | L | `02-publish-again-and-choose` | web + ui: boards A1 to A4, the selector, Publish changes, an earlier version read-only, the lines |
| `05-open-in-the-studio` | S | `04-studio-selector` | web: board C1, "Open in the studio" on Playbooks |

## Contract between the tickets

| What | Where | Made by |
|---|---|---|
| `PlaybookDraftDto` gains `installedVersion`, `newestVersion`, `nextVersion`, `unpublishedChanges`, `changes[]`, `whatChanged`; each piece gains `version`, `publishedVersion`, `changed` | every route that answers a draft | 01 |
| `GET /playbook-drafts/{id}/versions`, `GET …/versions/{version}`, `…/versions/{version}/guide`, `…/versions/{version}/files`, `…/versions/{version}/files/{**path}`; 404 `version_not_found` | titration | 01 |
| `PUT /playbook-drafts/{id}/what-changed` `{ text }`; 409 `not_published` | titration | 01 |
| `draft_published` answered only by `DELETE /playbook-drafts/{id}` | titration | 01 (writes), 02 (publish) |
| `POST /playbook-drafts/{id}/publish` on a published draft: next version; 409 `nothing_to_publish`, 409 `requirements_not_met` | titration | 02 |
| `POST /playbook-drafts/{id}/versions/{version}/publish`; 404 `version_not_found`, 409 `version_already_published` | titration | 02 |
| `PublishedPlaybookDto` gains `previousVersion`; `PlaybookDto` gains `conversationId`, `draftId` | titration | 02 |
| Tools `titration_publish_playbook` (`draftId`, optional `version`), `titration_write_playbook_what_changed` (`draftId`, `text`); `titration_get_playbook_draft` answers `versions` | mcp | 03 |
| Turn context line that starts "This Conversation holds a published playbook:" | assistant | 03 |
