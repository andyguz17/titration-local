# Ticket 02 · An analysis as a piece

Feature: `playbook-studio` · Epic: `03-pieces` · Size: M · Depends on: `02-studio-and-draft/02-assistant-tools-and-context`, `03-pieces/01-piece-strip-ui`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decisions 5, 6 and 7, Givens)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` and `.agents/skills/ui/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` ("Walkthrough and why" points 4 to 7, "Patterns fixed here")
- Artboards in `docs/design/mockups/conversation-first/project/`: `Studio.dc.html`; and, until epic 01 folds them in, `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/proposal/project/Studio-Empty.dc.html` and `Piece-Broken.dc.html`
- The draft store and its routes: `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/epics/02-studio-and-draft/tickets/01-draft-store/spec.md`; the studio tools and the turn context: `.../02-assistant-tools-and-context/spec.md`; the studio panel, its header, its tabs and `?playbook=<draftId>`: `.../03-studio-mode-in-conversation/spec.md`
- `services/titration/Titration.Application/Playbooks/` and its `Drafts/` folder (the use cases of the draft), `services/titration/Titration.Application/Analyses/` (the page-analysis use cases, `ListConversationAnalyses`), `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (`POST /analyses/pages`, `GET /analyses/{id}/calculation-results`, the `ErrorDto` shape), `services/titration/README.md` ("Playbooks")
- `services/mcp/README.md`, `services/mcp/Titration/PlaybookTools.cs`, `PageAnalysisTools.cs`, `services/mcp/Results/ToolResult.cs`, `services/mcp/Titration.Mcp.Tests/PlaybookToolTests.cs`
- `apps/web/README.md` ("Conversation pages", "Rules", "Stores"), `apps/web/src/pages/conversation/` (`AnalysisPanel.tsx`, `AnalysisPageFrame.tsx`, `AnalysisVersionView.tsx`, `ArtifactPanelParts.tsx`, `useOpenNewVersionAfterChange.ts`, `ConversationComposer.tsx`), `apps/web/src/stores/` (`page-analysis.ts`, `block-seen.ts`), `apps/web/src/shell/boundary.test.ts`
- The mark of a new component: `packages/ui/src/page/new-mark.tsx`, `new-bar.tsx`

## Requirement

An analysis is a piece of the playbook draft, the expert sees the pieces in the studio, and the Assistant can add and remove them.

Service (`services/titration`):

1. **A piece from birth.** When a page analysis is created (`POST /analyses/pages`) with the `conversationId` of a Conversation whose draft has the status `draft`, it is added to that draft's `pieces` in the same step. Nothing else about creating an analysis changes; a Conversation with no draft, or with a published one, behaves as today.
2. **Add a piece**, use case `AddPlaybookPiece`: `POST /playbook-drafts/{id}/pieces` with `{ "kind": "analysis", "id": "<analysisId>" }` answers 200 with the draft. Adding a piece that is already there answers 200 and changes nothing. Refusals (`ErrorDto` with `code` and `message`): 404 `draft_not_found`; 404 `piece_not_found` when the Organization has no such analysis; 409 `not_in_conversation` when the analysis belongs to another Conversation; 409 `draft_published` when the draft is published; 400 for a `kind` other than `analysis` or `report` (`report` is accepted from ticket `03-report-as-piece`; until then it is refused with 400).
3. **Remove a piece**, use case `RemovePlaybookPiece`: `DELETE /playbook-drafts/{id}/pieces/{kind}/{pieceId}` answers 200 with the draft. The analysis itself is not deleted; it stays in its Conversation. Refusals: 404 `piece_not_found` when the draft has no such piece; 409 `guide_always` for the Guide; 409 `draft_published`; 409 `used_by_report` when a report of the draft reads the analysis, with `reports: [{ id, name }]` naming them (the check exists from this ticket; a draft has no report until ticket 03).
4. **The pieces of a draft.** In the draft's JSON (`GET /playbook-drafts/{id}` and every route that answers a draft) `pieces` lists the Guide first, always as `{ kind: "guide", id: "guide", name: "Guide for the Assistant" }` (ticket `02-studio-and-draft/01`), then the analyses and reports in the order they were added. Each analysis piece is `{ kind: "analysis", id, name, runs }`: `name` is the analysis's title as it is now (a renamed analysis shows its new name), `runs` is false when the newest result kept for any of its calculations is a failure, true otherwise. An analysis that was deleted leaves the pieces with it.
5. `updatedAt` of the draft moves when a piece is added or removed.

Tools (`services/mcp`, class `PlaybookDraftTools`):

6. `titration_add_playbook_piece` (`draftId`, `kind`, `id`): line `Added <name> to <draft name>`; data `{ added: true, pieces }`. When the piece was already there: `{ added: false, alreadyThere: true, pieces }`.
7. `titration_remove_playbook_piece` (`draftId`, `kind`, `id`): line `Removed <name> from <draft name>`; data `{ removed: true, pieces }`. A refusal the Assistant can act on is a result, not a tool error: `{ removed: false, reason: "used_by_report", reports: [{ id, name }] }` with the line `<name> was not removed: a report uses it`, and `{ removed: false, reason: "guide_always" }`. Any other refusal is a tool error with the service's sentence.
8. Both have a `[Description]` that says what the tool does and its limits (the analysis is not deleted; a report's analysis cannot be removed while the report is a piece), a title "Titration: ..." and `readOnlyHint` false. `services/mcp/README.md` lists them. They are on the Assistant's allow-list and in the skill `services/assistant/.agent/skills/product/playbook-studio/SKILL.md` (what each does and its limits, no script), and the studio context of the turn lists the pieces with their kind, id, name and `runs`.

Web (`apps/web`), inside the studio panel of ticket `02-studio-and-draft/03`, view Page:

9. **The strip.** `PieceStrip` shows the draft's pieces: `Guide for the Assistant` (`Always`), each analysis with its name (`Analysis`), then `Add an analysis or a report`. Pressing `Add an analysis or a report` puts the focus in the Conversation's composer (`Message to the Assistant`) and does nothing else: pieces are added by asking.
10. **The selected piece** lives in the address as `piece=<pieceId>` (`piece=guide` for the Guide), beside `playbook=<draftId>`. With no `piece`, the first analysis is the one shown. A `piece` the draft does not hold is dropped from the address. A reload keeps the selection.
11. **An analysis selected** shows the line `Preview with <Organization name> data` and, under it, the analysis's page in its newest version, drawn in the same frame the analysis panel uses and filled with the Organization's data. What the newest version added and the person has not seen carries the mark of `analysis-versions` (the Assistant's orb; pointing at it says `New in version N` with `Seen`, and `Seen` settles it) exactly as in the analysis panel. No `New` tag is drawn.
12. **A piece that does not run** (`runs` false) is marked in the strip (`notRunning`) and, selected, shows above its page the note `This analysis no longer runs` / `The data it reads has changed since the draft was made. Ask the Assistant to fix it. Publish stays off until every piece runs.`
13. **The Guide selected** shows the one line `Ask for the Guide once the pieces are there.` until ticket `04-guide-and-source/03-guide-view` draws the Guide. (Derived copy: no board draws this state.)
14. **No pieces** (only the Guide): with no `piece` in the address the panel reads `No pieces yet` and `Ask for an analysis in the conversation. It shows here as the first piece.`
15. **Following the Conversation.** When a turn of the Conversation ends, the draft is read again: a piece added or removed in that turn shows or leaves the strip without a reload, and a selected piece that was removed gives way to the default of point 10. A new version of the selected analysis shows as it does in the analysis panel.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a Conversation with a draft, when an analysis is created in that Conversation, then `GET /playbook-drafts/{id}` lists it in `pieces` with kind `analysis`, its title as `name` and `runs`.
2. `POST /playbook-drafts/{id}/pieces` adds an analysis of the same Conversation (200, idempotent) and refuses one of another Conversation with 409 `not_in_conversation`.
3. `DELETE /playbook-drafts/{id}/pieces/analysis/{analysisId}` removes the piece (200), `GET /analyses/{analysisId}` still answers 200, and `DELETE …/pieces/guide/guide` answers 409 `guide_always`.
4. An analysis whose calculation fails is a piece with `runs` false; the strip marks it `does not run` and its page shows `This analysis no longer runs`.
5. The MCP server lists `titration_add_playbook_piece` and `titration_remove_playbook_piece`, each with a description, a title and `readOnlyHint` false.
6. The studio shows the strip with `Guide for the Assistant`, `Always`, the analysis's name, `Analysis` and `Add an analysis or a report`, and the line `Preview with Northgate Health data` over the analysis's page.
7. Pressing `Add an analysis or a report` leaves the focus in the composer named `Message to the Assistant`.
8. After the Assistant changes the page on request, the changed part carries the orb whose accessible name starts `New in version`, and no element reading exactly `New` is in the panel.
9. After the Assistant removes a piece on request, the strip no longer shows it, without a reload.
10. With the last analysis removed, the panel reads `No pieces yet` and `Ask for an analysis in the conversation. It shows here as the first piece.`

## Constraints

- Every query and command is scoped by `X-Organization-Id`; a draft or an analysis of another Organization is not found.
- Shared error codes: 404 `draft_not_found` for a draft the Organization does not have, 409 `draft_published` for any write on a published draft.
- Use cases live under `services/titration/Titration.Application/Playbooks/Drafts/`, the studio tools in the MCP class `PlaybookDraftTools`, and what the Assistant knows about them in `services/assistant/.agent/skills/product/playbook-studio/SKILL.md`; a tool this ticket adds is added to that skill and to the allow-list in this ticket.
- The shared contract is fixed: the draft's JSON (`id`, `conversationId`, `name`, `purpose`, `status`, `pieces`, `openQuestions`, `questions`, `startedFrom`, `createdAt`, `updatedAt`), the tool names, `used_by_report`, `?playbook=<draftId>`, and the address parameters `view=about|source`, `piece=` and `file=` that ticket `02-studio-and-draft/03` defines and reserves. This ticket adds `runs` to a piece, gives `piece=` its behaviour and adds the two piece routes; it changes nothing else of tickets 02/01 to 02/03.
- The web reads and writes only through its stores and `services/`; pages never call HTTP; the client types come from `apps/web/src/services/titration/openapi.gen.ts` (generated, ADR 0015). The web never adds or removes a piece itself: no control on screen does it.
- The analysis page is drawn by the existing frame and marks; nothing of `analysis-versions` is copied or restyled. The analysis panel's own behaviour and tests do not change.
- No modal, no card, no overflow menu; only `@helios/ui` parts; tokens, not hex.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping".
- Tool descriptions say what a tool does and its limits; they never script how the Assistant behaves. How the Assistant words a refusal is its judgement.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A report as a piece and the real case of `used_by_report` (ticket `03-report-as-piece`).
- The Guide's content (epic 04), About and Publish (epic 05), the Discard bin (`02-studio-and-draft/05`).
- Save to Library, the version list and Source of the analysis inside the studio; they stay in the analysis panel.
- Deleting an analysis when its piece is removed; reordering pieces.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: handler and endpoint tests in `services/titration/Titration.Tests/Playbooks/`, tool tests in `services/mcp/Titration.Mcp.Tests/`, web tests beside the studio panel's.
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/mcp check` and `test`, `pnpm --filter @titration/web check` and `test` (the boundary test included) are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids (draft id, piece id, Organization), no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
