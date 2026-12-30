# Ticket 05 · Discard a draft

Feature: `playbook-studio` · Epic: `02-studio-and-draft` · Size: S · Depends on: `02-studio-and-draft/03-studio-mode-in-conversation`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` (the feature brief) and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decision 9; decision 8 for what happens after Publish)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` (the walkthrough point of `Studio-Discard`; "Patterns fixed here")
- Artboards, in `docs/design/mockups/conversation-first/project/` (after epic 01 folds them; until then the proposal's `Discard.dc.html` and `Discard-Confirm.dc.html` in `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/proposal/project/`): `Studio-Discard.dc.html` (the confirmation in place), `Studio-About.dc.html`, `Studio.dc.html`, `Studio-Source.dc.html` (the bin beside Close in every view), `Studio-Published.dc.html` (no bin)
- The contract: ticket `02-studio-and-draft/01-draft-store` (`DELETE /playbook-drafts/{id}`, 204, 404 `draft_not_found`, 409 `draft_published`); the studio panel, its header and how the conversation leaves the studio: ticket `02-studio-and-draft/03-studio-mode-in-conversation` (points 5 and 8)
- `apps/web/README.md`; the studio panel and its store as ticket 03 built them in `apps/web/src/pages/conversation/` and `apps/web/src/stores/`; a confirmation in place as the product already does one: `apps/web/src/pages/conversations/` (deleting conversations with the selection foot) and the test `apps/web/src/shell/ConversationsDelete.test.tsx`
- `packages/ui/src/components/` (`icon-button`, `selection-foot`, `confirm-box`, `artifact-panel`), `packages/ui/README.md`

## Requirement

A draft is thrown away from the studio with a bin and one confirmation in place.

1. **The bin.** The studio panel's header shows an icon button with the bin, named `Discard this playbook` (accessible name and hint), directly before `Close`, in every view of a draft (Page, About, Source, and the Guide and report views the later tickets add, since it belongs to the header). It is shown only while the draft's status is `draft`: a published playbook's header has no bin.
2. **The confirmation in place.** Pressing the bin opens a line under the header, above the body, in the form of the selection foot (a group named `Discard this playbook`): the bold text `Discard this playbook?`, the text `The Guide and the working notes are deleted. The analyses and reports stay in this conversation.`, the button `Cancel` and the danger button `Discard` with the bin icon. Nothing else on the panel moves or is covered; it is not a dialog. While it is open the bin is shown pressed; pressing the bin again or `Cancel`, or the Escape key while the focus is inside the line, closes it and nothing changes. Changing the view keeps the line open; Close closes the panel and the line with it. Opening it moves the focus to `Cancel`.
3. **Discard.** Pressing `Discard` removes the draft (`DELETE /playbook-drafts/{id}`, use case `DiscardPlaybookDraft`); while the request runs both buttons are busy. On 204, or on 404 `draft_not_found` (it was already discarded elsewhere):
   - the conversation is an ordinary one at once (ticket 03, point 8): no line under the composer, the ordinary placeholder, no line `Making a playbook from …` and no draft row in the thread;
   - the right side shows the analysis the draft was started from: the address becomes `/conversations/<id>?analysis=<startedFrom.analysisId>` and the analysis panel is back, with `Save as playbook` again; a draft started from nothing leaves the address with nothing open on the right (`/conversations/<id>`);
   - the analyses and reports of the conversation are untouched and their rows still open them;
   - the draft is gone from the Playbooks page the next time it is shown (the drafts store no longer holds it).
4. **Discard does not work.** Any other failure leaves the draft and the panel as they were and turns the line into the failure form, with the red mark: `Could not discard` / `Nothing was deleted. The draft is as you left it.` (derived) and the buttons `Cancel` and `Try again`; `Try again` sends the request again. A 409 `draft_published` closes the line and reads the draft again (its header then has no bin). This failure line is not drawn on a board: it follows `Studio-Publish-Failed`; the implementer reports it so pending row 297 gains it.
5. **By asking.** Discarding by asking the Assistant is `02-studio-and-draft/02-assistant-tools-and-context`'s tool; the page follows it through ticket 03's read after a turn. Nothing is built here for it.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the studio open on a draft, then a button named `Discard this playbook` is directly before `Close`; it is there on Page and on every other view that can be picked.
2. Given the bin is pressed, then under the header the group `Discard this playbook` shows `Discard this playbook?`, `The Guide and the working notes are deleted. The analyses and reports stay in this conversation.`, `Cancel` and `Discard`; the body of the panel is still visible and no dialog is open.
3. Given the confirmation is open, when `Cancel` is pressed, then the line goes, the draft still exists in the service and the studio is as before.
4. Given the confirmation is open, when `Discard` is pressed, then the service no longer has the draft; the address is `/conversations/<id>?analysis=<the analysis it started from>`; the analysis panel shows that analysis with `Save as playbook`; there is no line `You are making a playbook` under the composer and no line `Making a playbook from` in the thread; the analysis still exists in the service.
5. Given a draft started from nothing, when it is discarded, then the address is `/conversations/<id>` with nothing on the right and the composer has no line under it.
6. Given the draft was discarded, when Playbooks is opened, then no row of that draft is listed.
7. Given the discard request fails, then `Could not discard` and `Nothing was deleted. The draft is as you left it.` show with `Try again`; the draft still exists; `Try again` discards it once the service answers.
8. Given a published playbook's panel, then it has no button named `Discard this playbook`.

## Constraints

- AGENTS.md rule 9: the words on screen are Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping".
- No modal, no dialog, no card: the confirmation is a line of the panel, in place, under the header. Only `@helios/ui` parts and tokens, no hex; the danger button is the variant `@helios/ui` already has.
- Copy exactly as above (decision 9 of the feature folder's brief).
- The discard goes through the store of the draft (ticket 03) and the services layer; no page calls HTTP; only `shell/` knows the router.
- Discarding never deletes or changes an analysis, a report or the conversation.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A discard control on the Playbooks page or in the list of conversations.
- Deleting a conversation with its draft (`02-studio-and-draft/01-draft-store` and `02-assistant-tools-and-context`).
- The Assistant's tool and how it asks before discarding.
- What the header shows after Publish (`05-about-and-publish/03-publish-and-install`); this ticket only makes the bin depend on the status.
- An undo.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included); when `@helios/ui` is touched, `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` too.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
