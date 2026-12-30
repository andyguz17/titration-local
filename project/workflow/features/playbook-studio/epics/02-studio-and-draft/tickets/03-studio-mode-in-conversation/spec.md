# Ticket 03 · The studio in the conversation

Feature: `playbook-studio` · Epic: `02-studio-and-draft` · Size: M · Depends on: `02-studio-and-draft/01-draft-store`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` (the feature brief; scenario S1) and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decisions 2, 5, 7, 9; Givens; pending row 297)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` (walkthrough point 4; "Patterns fixed here": the studio is a mode of the same surface)
- Artboards, in `docs/design/mockups/conversation-first/project/` (after epic 01 folds them; until then `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/proposal/project/`): `Artifact-NoPlaybook.dc.html` (Save as playbook), `Studio.dc.html` (the header, the line under the composer, the conversation line), `Studio-Empty.dc.html` (a playbook with nothing yet), `Studio-About.dc.html` and `Studio-Source.dc.html` (the same header in the other views)
- The contract: ticket `02-studio-and-draft/01-draft-store` (routes, the draft's JSON with `startedFrom` and `createdAt`, error codes)
- `apps/web/README.md` (Rules: pages never call HTTP, stores do; only `shell/` imports the router; `shell/boundary.test.ts`), `packages/ui/README.md`
- The panels this one imitates: `apps/web/src/pages/conversation/` (`ConversationPage.tsx`, `AnalysisPanel.tsx`, `ReportPanel.tsx`, `ArtifactPanelParts.tsx`, `AnalysisVersionView.tsx`, `AnalysisPageFrame.tsx`, `SaveFailure.tsx`, `ConversationComposer.tsx`, `composer-placeholder.ts`, `savedSubtitle.ts`)
- `apps/web/src/shell/` (`artifactLinks.ts`, `AssistantTurnArtifacts.tsx`, `useOpenByItself.ts`, `useOpenAnalysis.ts`, `useOpenReport.ts`, `useConversationAddress.ts`, `savedVersionLines.ts`, `openedOnTheRight.ts`, `AssistantConversation.tsx`) and the tests `ConversationAnalysisPanel.test.tsx`, `ConversationReportPanel.test.tsx`, `ConversationVersionLines.test.tsx`
- `apps/web/src/stores/` (`page-analysis.ts`, `page-report.ts`, `saved-versions.ts`, `assistant.ts`), `apps/web/src/services/titration/` (the generated `openapi.gen.ts`, ADR 0015)
- `packages/ui/src/components/` (`artifact-panel`, `composer`, `thread-status`, `empty`, `icon-button`)

## Requirement

A conversation with a playbook draft is in the studio: the draft is on the right, a line under the composer says so, and it is the same after leaving and coming back. The person gets there with Save as playbook on an analysis.

1. **Save as playbook.** The header of the analysis panel shows the button `Save as playbook`, before `Save to Library`, when the analysis was made by the Assistant with no playbook (its origin kind is `assistant`), it is open beside a conversation, and that conversation has no draft. It is not shown for an analysis that came from a playbook, for an analysis opened from the Library outside a conversation, or while the conversation already has a draft. Pressing it starts the draft (`POST /playbook-drafts` with this conversation and this analysis, use case `StartPlaybookDraft`); on 201 the same conversation enters the studio with no navigation to another page: the address becomes `/conversations/<id>?playbook=<draftId>` (`analysis`, `version` and `view` leave the address) and the studio panel takes the place of the analysis panel. While the request runs the button is busy and cannot be pressed twice. A 409 `draft_exists` is treated as success: the conversation's draft is read and opened. Any other failure leaves the analysis panel as it was and shows, in the place and form of the failed save to the Library (`SaveFailure`), `The playbook could not be started. Nothing was changed; try again.` (derived: no board draws it); the button stays.
2. **The address.** `playbook=<draftId>` in the address of a conversation opens the studio panel; it is the third artifact kind beside `analysis` and `report` (`ArtifactKind` in `artifactLinks.ts`). One thing is on the right at a time: opening the studio takes `analysis`, `report`, `document`, `page`, `cite`, `view` and `version` out of the address; opening an analysis, a report or a document takes `playbook` out. If a hand-written address carries several, `playbook` wins. The whole address of the studio is `?playbook=<draftId>&view=about|source&piece=<pieceId>&file=<path>`. This ticket defines `playbook` and `view` (`view=about`, `view=source`; Page is the address without `view`) and reserves the other two: `piece` names the piece selected on Page (`piece=guide` for the Guide) and belongs to `03-pieces/02-analysis-as-piece`; `file` names the file open in Source and belongs to `04-guide-and-source/04-working-notes-source-download`. This ticket never writes `piece` or `file`, keeps them in the address when the view changes, and takes them out with `playbook` when the studio closes or another thing opens on the right. A reload and the browser's back keep the address.
3. **In the studio.** A conversation is in the studio while `GET /conversations/{conversationId}/playbook-draft` answers a draft whose status is `draft`. The web reads it when the conversation is reached, after every turn of the conversation ends, and after Save as playbook. While it is in the studio:
   - under the composer the line reads exactly `You are making a playbook. Nothing is published until you choose Publish.`, whichever panel is open and also when none is;
   - the composer's placeholder, when idle, is `Say what the playbook should show or let people choose`;
   - the conversation shows one small line (the form of `Saved to the Library`, with its check mark) at the moment the draft was created: `Making a playbook from <title>` with the title of the analysis it was started from (`startedFrom.title`), or `Making a new playbook` when it was started from nothing. In a conversation with no turn yet the line is the first thing of the thread. Directly under that line there is one row for the draft, in the form of the row an analysis leaves under an answer: the playbook icon, the draft's name and the muted line `Playbook`, which reads `Playbook · open on the right` and is outlined while the studio is open. Pressing it opens the studio (`?playbook=<draftId>`). Derived: no board draws this row; it is what brings the studio back after Close, and the implementer reports it so a pending row is raised.
   - a turn whose tool results carry a link with `?playbook=<id>` leaves the same row under its answer (`AssistantTurnArtifacts`), and the first such link of a running turn opens the studio by itself under the rule `useOpenByItself` follows for the other two kinds (once per turn, Close is respected, one already open stays).
4. **Coming back.** When a conversation in the studio is reached with nothing named for the right side in the address (no `playbook`, `analysis`, `report` or `document`), the address is replaced with `?playbook=<draftId>` once, so the studio shows as it was left. Close is respected afterwards within that visit: Close takes `playbook`, `view`, `piece` and `file` out of the address, the panel goes, the line under the composer stays, and the row of point 3 reopens it.
5. **The panel's header** (the panel is named `Playbook` for assistive technology): the playbook icon; the draft's `name` as the title; the subtitle `Playbook · draft, not published`; the segmented control with `Page`, `Try it`, `About`, `Source`; the button `Publish`; the bin (ticket `05-discard`; this ticket leaves its place free, directly before Close); `Close`. The menu rests on its rail while the studio is open, as for an analysis.
   - `Try it` is always disabled, with the hint `Comes with Try it` (feature `playbook-try-it`).
   - `About` and `Source` are drawn disabled in this ticket (a drawn control without its functionality is shown disabled); `05-about-and-publish/02-about-view` enables About and `04-guide-and-source/04-working-notes-source-download` enables Source, each with its body. This ticket builds the `view` address rule of point 2 and a body slot per view so those tickets only fill them.
   - `Publish` is drawn disabled in this ticket; `05-about-and-publish/03-publish-and-install` gives it its rule, its hints and what the header shows once published (`Installed`, the published subtitle, no line under the composer; a published draft carries `playbookId`, `version` and `publishedAt`). On the finished feature the three are enabled by those tickets, so no validation step asserts them disabled.
6. **Page.** The Page view shows the selected piece. In this ticket, with no `piece` in the address, the selected piece is the first analysis among the draft's `pieces`, shown with the same page view the analysis panel uses for the newest version, with the Organization's data; the strip of pieces and choosing another piece come with `03-pieces/02-analysis-as-piece` (the part `PieceStrip` of `03-pieces/01-piece-strip-ui`), the Guide's own view with `04-guide-and-source/03-guide-view`. When the draft has no analysis and no report (New playbook, ticket `04-drafts-in-playbooks`), the body shows the empty state `No pieces yet` / `Ask for an analysis in the conversation. It shows here as the first piece.` (board `Studio-Empty`). The Assistant's paragraph and the two suggested questions drawn on that board illustrate a turn; nothing of them is built.
7. **The composer's item.** While the studio is open, the turn sent names the draft as the item of the page: `{kind: "playbook", id: <draftId>, label: <name>}` (`02-studio-and-draft/02-assistant-tools-and-context` makes the assistant service accept it).
8. **Leaving the studio by itself.** When a read of point 3 answers 404 where a draft was (it was discarded by asking the Assistant, or with the bin), the conversation is an ordinary one at once: the line under the composer, the placeholder, the conversation line and its row go; if the studio panel was open, `playbook` and `view` leave the address.
9. **Loading, missing, not read** (pending row 297: built from what the analysis panel shows in those states). While the draft of the address is being read: the loading form of the analysis panel. A `playbook` id the Organization does not have: the Close-only header and `This playbook does not exist.`. A read that fails: the Close-only header, `This playbook could not be loaded.`, `Nothing was lost. Try again in a moment.` and `Try again`, which reads again. Both texts are derived from the analysis panel's. When the conversation's draft cannot be read at all, the conversation works as an ordinary one and no line under the composer is shown.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a conversation with an analysis made by the Assistant open on the right and no draft, then the header has `Save as playbook` and `Save to Library`; given the analysis came from a playbook, `Save as playbook` is not there.
2. Given that analysis, when `Save as playbook` is pressed, then the page stays on the same conversation, the address has `playbook=<draftId>` and no `analysis`, the panel named `Playbook` shows the analysis's title as its title and `Playbook · draft, not published`, and the service has a draft for the conversation whose second piece is that analysis.
3. Given the studio open, then the header has `Page` (selected), `Try it` (disabled, hint `Comes with Try it`), `About`, `Source`, `Publish` and `Close`, and the Page view shows the page of the analysis.
4. Given a conversation in the studio, then the line `You are making a playbook. Nothing is published until you choose Publish.` is under the composer, the placeholder is `Say what the playbook should show or let people choose`, and the conversation shows `Making a playbook from <the analysis's title>` with the draft's row under it.
5. Given a conversation in the studio, when its plain address `/conversations/<id>` is opened, then the address becomes `/conversations/<id>?playbook=<draftId>` and the studio shows.
6. Given the studio open, when Close is pressed, then the panel goes, the address has no `playbook`, the line under the composer stays; pressing the draft's row opens the studio again and its line reads `Playbook · open on the right`.
7. Given the studio open and an analysis row of the conversation pressed, then the analysis panel is on the right with no `playbook` in the address and no `Save as playbook` in its header; the draft's row brings the studio back.
8. Given a draft with no analysis and no report, when its address is opened, then the panel is titled with its name and shows `No pieces yet` and `Ask for an analysis in the conversation. It shows here as the first piece.`, and the conversation shows `Making a new playbook`.
9. Given `?playbook=<an id that does not exist>`, then `This playbook does not exist.` shows with Close; given a failing read, `This playbook could not be loaded.` with `Try again`, and pressing it reads again.
10. Given the studio open and a turn sent, then the turn's context carries the item `{kind: "playbook", id: <draftId>, label: <name>}`.
11. Given the draft is discarded outside the page while the studio is open (through the service), when the next turn of the conversation ends, then the panel, the line under the composer and the conversation line are gone and the address has no `playbook`.
12. Given starting the draft fails, then `The playbook could not be started. Nothing was changed; try again.` shows, the analysis panel is still there with `Save as playbook`.

## Constraints

- AGENTS.md rule 9: the words on screen are Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping".
- No modals, no cards; only `@helios/ui` parts and tokens, no hex. A part the studio needs and `@helios/ui` lacks (for example a line under the composer) is added to `@helios/ui` with its story and test, not written in the page.
- The studio panel imitates the analysis and report panels part by part; what the three need (the header skeleton with Close, the not-found / failed / loading forms, the row under an answer, opening by itself) is generalised so the three use it, not copied. The behaviour and copy of the analysis and the report do not change: `ConversationAnalysis*.test.tsx`, `ConversationReport*.test.tsx` and `ConversationVersionLines.test.tsx` stay green.
- The draft is read and started only through the routes of ticket 01, from a store (`playbook-draft`) with the HTTP calls in the services layer and the types generated from the OpenAPI document; no page calls HTTP; only `shell/` knows the router (the hook for the `playbook` address parameter lives in `shell/` next to `useOpenAnalysis` and `useOpenReport`).
- The web never writes the Guide, the pieces or any file of the draft.
- Copy exactly as above.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The bin and the confirmation (ticket `05-discard`).
- New playbook and the Playbooks page (ticket `04-drafts-in-playbooks`).
- The strip of pieces, pieces added or removed by asking, the report as a piece (`03-pieces`); the Guide view, Source, Download (`04-guide-and-source`); About, Publish, the published header and the line `Published for <Organization> and installed · version 1.0.0` (`05-about-and-publish`).
- Drawing the states of pending row 297 on the canvas.
- A way for the Assistant to start a draft.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included); when `@helios/ui` is touched, `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` too.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
