# Ticket 04 · Drafts on the Playbooks page

Feature: `playbook-studio` · Epic: `02-studio-and-draft` · Size: M · Depends on: `02-studio-and-draft/01-draft-store`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` (the feature brief) and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decisions 2 and 5; Givens)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` (walkthrough point 1; "Patterns fixed here": a notice inside a detail is a flat line of the page)
- Artboards, in `docs/design/mockups/conversation-first/project/` (after epic 01 folds them; until then `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/proposal/project/`): `Playbooks-Draft.dc.html` (the list with a draft, its detail, Continue), `Studio-Empty.dc.html` (where New playbook lands), `Playbooks.dc.html` and `Playbooks-Empty.dc.html` (New playbook on, the Drafts filter)
- The contract: ticket `02-studio-and-draft/01-draft-store` (`GET /playbook-drafts`, `GET /playbook-drafts/{id}`, `POST /playbook-drafts`, the draft's JSON); the address of the studio and its empty state: ticket `02-studio-and-draft/03-studio-mode-in-conversation`
- `apps/web/README.md` (Rules: pages never call HTTP, stores do; only `shell/` imports the router; `shell/boundary.test.ts`)
- The page this extends: `apps/web/src/pages/playbooks/` (`PlaybooksPage.tsx`, `PlaybookDetail.tsx`, `PlaybooksStates.tsx`, `rows.ts`, `routes.tsx`), `apps/web/src/stores/playbooks.ts`, `apps/web/src/shell/usePlaybooksNavigation.ts`, `apps/web/src/shell/href.ts`, the tests `apps/web/src/shell/PlaybooksPage.test.tsx` and `PlaybooksInstall.test.tsx`
- How a conversation is created and reached: `apps/web/src/shell/useStartConversation.ts`, `useConversationAddress.ts`, `apps/web/src/stores/assistant.ts`, `apps/web/src/services/assistant/`; how the Library writes "updated" times: `apps/web/src/pages/library/LibraryTable.tsx`
- `packages/ui/src/components/` (`list-detail`, `list-search`, `badge`, `piece-line`, `requirement-line`, `button`)

## Requirement

The Playbooks page is where a draft is found again and where a playbook is started from nothing.

1. **New playbook.** The button `New playbook` at the top of the Playbooks page is enabled in every state of the page. Pressing it creates a conversation (the assistant service's `POST /conversations`, with the Playbooks page as its origin), starts a draft for it with no analysis (`POST /playbook-drafts`, use case `StartPlaybookDraft`) and takes the person to `/conversations/<conversationId>?playbook=<draftId>`: a new conversation in the studio, with the panel titled `New playbook`, `No pieces yet` / `Ask for an analysis in the conversation. It shows here as the first piece.`, the line under the composer and the conversation line `Making a new playbook` (all built by ticket `03-studio-mode-in-conversation`). While the two requests run the button is busy and cannot be pressed twice. If either fails, the person stays on Playbooks and a flat notice line under the page head reads `The playbook could not be started. Nothing was changed; try again.` (derived: no board draws it); no draft without a conversation is left behind as far as the web can undo it (a conversation that was created and got no draft is deleted again). The draft is on the Playbooks page from that moment.
2. **Drafts in the same list.** The list shows the Organization's drafts (`GET /playbook-drafts`, use case `ListPlaybookDrafts`) together with the catalog (`GET /playbooks`): the drafts first, last changed first, then the catalog in its order. A draft's row shows its `name`, a line with what it holds, and the tag `Draft` (the accent tag, as the board draws it). The line counts its pieces: `1 analysis`, `2 analyses`, `1 report`, joined with ` · ` (`1 analysis · 1 report`); a draft with no analysis and no report reads `Guide only` (derived: the board draws only a draft with pieces). A draft has no topic, so the line names none (the board's "Patient safety" is sample text of a published playbook).
3. **The filter.** The segmented control has four options, always, each with its count: `All` (the catalog's playbooks plus the drafts), `Installed`, `Available` (both unchanged: drafts are in neither) and `Drafts` (the drafts; `0` when there is none). Picking `Drafts` lists only drafts. With no draft and `Drafts` picked, the list shows the sentence the page uses for a filter with no result.
4. **The search** covers drafts by name, with the same rule it applies to a playbook's name, in every filter.
5. **A draft's address** is `/playbooks/drafts/<draftId>` (a catalog playbook stays `/playbooks/<id>`). Selecting a draft's row goes there; a reload keeps it; the row is marked as the current one. When the bare `/playbooks` address is opened, the first row of the list is selected as today, which is a draft when one exists.
6. **A draft's detail** (board `Playbooks-Draft`), read from `GET /playbook-drafts/{id}` (use case `GetPlaybookDraft`):
   - the head: the playbook icon, the `name`, the line `Draft, not published · made at <Organization's name> · last changed <when>` (`<when>` from `updatedAt`, written as the Library writes an update time, for example `today 09:20`), and the primary button `Continue`;
   - the `purpose` as a paragraph, when it is not empty;
   - a flat notice line with the amber mark: `Not published yet` / `Continue opens its conversation, where it is made and published.`;
   - `Questions it answers`: each of `questions` on a line; the section is left out while there is none;
   - `What is inside`: one line per analysis (its name, `Analysis`), one per report (its name, `Report`), and the Guide last: `Guide for the Assistant` with `1 question for you still open` / `<N> questions for you still open` from `openQuestions`, or `Always` when none is open (derived from the strip of `Studio-Empty`).
   - No Install, no Remove, no requirements section: a draft is not installable.
7. **Continue** opens `/conversations/<conversationId>?playbook=<draftId>`: the draft's conversation, in the studio.
8. **States.** While the drafts are being read the page shows its loading form as for the catalog; if the drafts cannot be read and the catalog can, the page shows the catalog and the counts without drafts, and the `Drafts` filter picked shows the page's could-not-load notice with its retry. A draft id the Organization does not have shows `This playbook does not exist.` with `All playbooks`, as an unknown playbook does. The empty catalog sentence of `Playbooks-Empty` stays as it is when there is neither a playbook nor a draft; with a draft and no catalog playbook the list shows the draft.
9. **Fresh after changes.** The list of drafts is read again when the Playbooks page is reached, so a draft started, renamed, published or discarded elsewhere shows as it is now. A published playbook is no longer a draft: it is in the catalog (`05-about-and-publish/03-publish-and-install`).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the Playbooks page, then `New playbook` is enabled and the filter shows `All`, `Installed`, `Available` and `Drafts`, each with a count.
2. Given `New playbook` is pressed, then within a few seconds the address is `/conversations/<id>?playbook=<draftId>`, the panel named `Playbook` is titled `New playbook` and shows `No pieces yet`, and the service lists a draft for that conversation with the Guide as its only piece.
3. Given a draft exists, when Playbooks is opened, then its row is in the list with its name and the tag `Draft`, above the catalog's rows; `All` counts it and `Drafts` shows the number of drafts; `Installed` and `Available` show what they showed before the draft existed.
4. Given `Drafts` is picked, then only drafts are listed; given the name of a draft is typed in the search, then its row is listed and rows that do not match are not.
5. Given a draft started from an analysis, then its row line reads `1 analysis`; given one started from nothing, `Guide only`.
6. Given a draft's row is selected, then the address is `/playbooks/drafts/<draftId>` and the detail shows the name, a line starting `Draft, not published · made at Northgate Health · last changed`, the button `Continue`, the notice `Not published yet` with `Continue opens its conversation, where it is made and published.`, and under `What is inside` the analysis with `Analysis` and `Guide for the Assistant`; there is no `Install` button.
7. Given `Continue` is pressed, then the address is `/conversations/<conversationId>?playbook=<draftId>` and the studio shows that draft.
8. Given `/playbooks/drafts/<an id that does not exist>`, then `This playbook does not exist.` shows with `All playbooks`.
9. Given the draft is discarded and Playbooks is opened again, then its row is gone and `Drafts` counts one fewer.
10. Given starting fails, then `The playbook could not be started. Nothing was changed; try again.` shows on Playbooks and the address does not change.

## Constraints

- AGENTS.md rule 9: the words on screen are Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping".
- No modals, no cards; list and detail as the page is today; only `@helios/ui` parts and tokens, no hex. The notice is the flat line the catalog's notices use.
- The catalog's behaviour and copy do not change: installing, removing, the requirement lines, the states of `PlaybooksStates.tsx`; `PlaybooksPage.test.tsx` and `PlaybooksInstall.test.tsx` stay green (their expectations change only where this ticket says: New playbook enabled, the fourth filter option).
- Drafts are read through a store (`playbook-drafts`) with the HTTP calls in the services layer and the types generated from the OpenAPI document; no page calls HTTP; only `shell/` knows the router (the draft's address lives with `usePlaybooksNavigation`).
- The Library never lists drafts; nothing is added there.
- Copy exactly as above.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The studio in the conversation, its header, its empty state and the line under the composer (ticket `03-studio-mode-in-conversation`); the bin (ticket `05-discard`).
- Editing the name, the purpose or the questions (`05-about-and-publish/02-about-view`); Publish and the published playbook's row in the catalog (`05-about-and-publish/03-publish-and-install`).
- Discarding a draft from the Playbooks page: it is discarded in its conversation.
- A topic for a draft.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
