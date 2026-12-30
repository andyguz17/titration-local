# Playbook versions, studio clarity and fixes

Slug: `playbook-versions-and-fixes` · Created: 2026-12-09 · Branch: `feat/playbook-versions-and-fixes` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes`

One pull request for everything (the owner's decision, 2026-12-09): a release follows it.

## Request

The owner's list, translated:

- After publishing a new playbook, changing one of its pieces in the same session cannot reach the published playbook; using the playbook gives the version from publish time and the changes are lost.
- Reports have their charts broken, and a report shows no chart in the studio while the playbook is made.
- A screenshot cannot be pasted into the composer and a document cannot be dropped on it; only Attach works.
- Opening Playbooks is slow: it loads, and after leaving and coming back it loads again when the kept answer should be shown.
- A new playbook only says "No pieces yet"; it should explain what a playbook is and how one is made.
- The studio never says the version of the playbook, and it is unclear which version is kept and which one people get.
- A published playbook cannot be entered again to see what it holds.
- The Assistant says it has no tool to save or to publish a playbook.
- The "Add an analysis or a report" button seems to do nothing.

## Understanding

A playbook made in the studio gets versions. After Publish the conversation stays the studio; a change makes the next version, not published yet, and a selector under the header says which version is shown, which one people get and which is installed. Publish changes publishes it; choosing another version in the selector and publishing it is how one goes back. Only one version is published at a time. The Assistant can publish when asked. A playbook made here is reopened from Playbooks. A new playbook explains itself with a drawn, moving path and three steps. Files are dropped anywhere on the conversation and screenshots are pasted. Two defects are fixed: Playbooks waiting 18 s whenever the kept requirement answers age out, and report figures failing with "This piece could not be shown".

## Scope

In:
- Versions of an Organization-made playbook: publish again, the selector, publishing a chosen version, one published at a time, the installation follows the published version
- The Assistant in a published playbook's conversation: it knows the playbook, changes its pieces, Guide, About and notes, and publishes when asked
- "Open in the studio" on Playbooks for a playbook the Organization made
- New playbook: the path and the three steps with examples, gone with the first piece
- The Add button of the strip: takes the person to the composer with two ways to start
- A report piece in the studio draws its figures
- A draft says its versions: the playbook in the header, each piece in the strip and beside the preview line
- Dropping files anywhere on the conversation and pasting a screenshot, on Start and in a conversation
- Playbooks: requirement answers kept until new data is received or Check again; the page shows what it last had while it reads again
- Report figures: a block written as a conditional expression is found
- The boards folded into the canvas sources, the briefs, the pending rows

Out:
- "Update available" for playbooks Helios ships, what changes between versions written for the reader: `playbook-update`
- Try it: `playbook-try-it`
- Deleting a playbook the Organization made (issue #555 item 5)
- The other items of issue #555
- Attach on the Library's ask composer (it has none today)
- A release: it follows the pull request and is not part of it

## Decisions from the briefing

Decided with the owner on 2026-12-09 on the proposal canvas "Playbooks and files · proposal 2026-12-09" (https://claude.ai/artifact/1UwVvruFD69efSBbKHaxRR; sources in `proposal/` of this folder).

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What happens to the conversation after Publish | It stays the studio. This replaces decision (8) of the Playbooks brief v3 ("the conversation leaves the studio") | Changes asked for later were silently lost |
| 2 | How a change reaches people | A change makes the next version, not published; the header button reads Publish changes | "más transparente y claro" |
| 3 | Where versions are said | One selector under the header, as an analysis has: the version shown, a tag Not published or Installed, what changed, and on the left "People get version X" or "People get this version". Installed is said once, in the selector, never also in the header | The owner found the header tag redundant |
| 4 | Going back | Choose an earlier version in the selector and publish it; it becomes the installed one again and the newer one stays in the list. No separate board | "con el selector de A4 no sería necesaria" |
| 5 | How many published | One at a time | The owner |
| 6 | The Assistant and Publish | It publishes when asked, the same as the button, and says which version people get | The owner was told "no tool to save or publish" |
| 7 | Version numbers | First publish 1.0.0; each new version raises the minor number (1.1.0, 1.2.0) | Matches the boards and `playbook-update` |
| 8 | Publishing installs | Publish changes moves the Organization's installation to that version in the same step, as the first Publish does | The publisher is the only Organization that has it |
| 9 | Saved work | An analysis saved from an earlier version stays as it is: it is its own copy (Playbooks brief, States) | Already decided |
| 10 | A new question that fits, when a person has a changed copy in the Library | The playbook answers it; the person's copy is used when opened from the Library | Analyst's recommendation, stated to the owner twice without objection; recorded in the brief as a given |
| 11 | New playbook | One board: eyebrow, a headline, the path of five stops that fills on a loop in the series colours, then three steps with a real example each. It goes away with the first piece | The owner: "ese tipo de placeholder vale oro" |
| 12 | Dropping a file | Anywhere on the conversation, one plain message "Drop files here / to add them to this conversation" | "tan simple como ChatGPT o Claude desktop" |
| 13 | Pasting | An image on the clipboard becomes an attachment named `Pasted image HH.mm.png`, shown as the chip every attachment has | Browsers name every pasted image `image.png` |
| 14 | The Add button | It focuses the composer and the Assistant's column offers two ways to start (an analysis, a report) | Today it only moves the cursor |
| 15 | Requirement answers | Kept until HIE reports a newer receipt or the person presses Check again; no time limit | The owner: "debería tener la versión cacheada" |

## What was found (read before planning a ticket)

- Publish is terminal today: `services/titration/Titration.Application/Playbooks/Drafts/PublishPlaybookDraft/PublishPlaybookDraftHandler.cs`, `PlaybookDraftReads.cs` (`BeingMade`, 409 `draft_published`), `PlaybookFiles/PlaybookPackageBuilder.cs` (`FirstVersion = "1.0.0"`, pieces read at their newest version, the packaged version of a piece is not stored), `Titration.Infrastructure/Playbooks/NpgsqlPlaybookDraftWriter.cs` (every write guarded by `status = 'draft'`), `ConversationDraftPieces.cs` (skips a published draft), `InstallPlaybook/InstallPlaybookHandler.cs` (pins the version, refuses a second install), migration `051_playbook_drafts.sql`.
- The Assistant: `services/assistant/src/conversation/infrastructure/playbook-draft-reader.ts` keeps only `status === 'draft'`; `system-prompt.ts` writes the draft line; `services/assistant/.agent/skills/product/playbook-studio/SKILL.md` says there is no tool to publish; `services/mcp/Titration/PlaybookDraftTools.cs`.
- Web studio: `apps/web/src/pages/conversation/PlaybookPanel.tsx`, `PlaybookPublish.tsx`, `PlaybookPieces.tsx`, `ReportPiece.tsx`, `apps/web/src/stores/playbook-draft.ts` (`draftInStudio`), `playbook-publish.ts`, `apps/web/src/shell/PlaybookPublishedLine.tsx`. The version selector of an analysis: `packages/ui/src/components/version-list/`, `AnalysisVersionLine.tsx`, `AnalysisVersionView.tsx`.
- Playbooks page: `apps/web/src/pages/playbooks/PlaybookDetail.tsx`, `PlaybooksPage.tsx` (calls `reset()` on mount), `apps/web/src/stores/playbooks.ts`; `PlaybookDto` carries no draft or conversation id (`Titration.Application/Playbooks/PlaybookDtos.cs`).
- Requirements: `Titration.Application/Playbooks/RequirementsChecker.cs` keeps answers per Organization and requirement for `Analyses:DataProfileMinutes` (15) and drops them on a newer HIE receipt; `ListPlaybooksHandler.cs` checks one playbook after another. Measured on the main stack 2026-12-09: `GET /playbooks` 18.4 s cold, 0.008 s warm; the last HIE receipt was a day old, so the wait is the 15 minute limit alone. `DataProfileKeeper` (`Titration.Application/Analyses/GetDataProfile/`) already answers kept state and refreshes behind.
- Report figure: reproduced on the report of conversation "What is the state of TPAD today": "This piece could not be shown", console `artifact-frame.failed {kind: block}`. The figure's block is `{byDayAndTest.status === "ok" ? (<Part id="arrivals-by-test">…</Part>) : null}`: the service records the block at the line of the expression (1438), the frame keeps only elements written on that line (`apps/web/src/artifact-frame/frame/page-jsx.ts`, `piece.tsx`), and `<Part>` is on the next line. The kept results were complete (6). Server side: `Titration.Application/Analyses/WritePage/PageBlocks.cs`, `PageReportResolver.cs`.
- Composer: `packages/ui/src/components/composer/composer.tsx` (a `<textarea>`, no paste or drop handler), `start-composer.tsx`, `apps/web/src/pages/conversation/ConversationComposer.tsx`, `StartAsk.tsx`, `apps/web/src/stores/documents.ts` (`attach`, the refusal lines), `packages/ui/src/components/document-chip/document-media.ts` (accepted kinds). Images already reach the model as image blocks; no service change is needed.
- Add button: `PlaybookPieces.tsx:61` calls `focusComposer`.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design` | Boards, briefs, pending rows 226 and 258 | `.agents/skills/refine-canvas/SKILL.md`, `mockup-artboards`, `design-brief` |
| `services/titration` | Versions, publish again, requirement answers, block lines | `.agents/skills/backend/SKILL.md`, ADR 0038 |
| `services/mcp`, `services/assistant` | The published playbook in the conversation, the publish tool | `.agents/skills/backend/SKILL.md`, the `playbook-studio` Assistant skill |
| `packages/ui`, `apps/web` | Selector, new playbook, drop and paste, report piece, Playbooks page | `.agents/skills/ui/SKILL.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design` | The decided boards are in the repo sources, the briefs and the pending table | 1 |
| `02-fixes` | Playbooks opens at once on a second visit; a report's figure draws | 2 |
| `03-files-without-attach` | Drop anywhere, paste a screenshot | 1 |
| `04-studio-clarity` | New playbook explains itself, Add helps, a report piece draws its figures, a draft says its versions | 4 |
| `05-playbook-versions` | A published playbook is changed, published again, rolled back, reopened, and the Assistant publishes | 5 |

## Design gaps recorded

Rows closed or changed by ticket `01-design/01-fold-boards`: 226 (editing a published playbook and going back: decided here), 258 (dropping and pasting: decided here). New rows for what stays open: the states of the selector while a publish is running or fails on a published playbook (follow `Studio-Publish-Failed`), and a playbook Helios ships has no "Open in the studio".

## Open questions

None. The briefing does not end with open questions.
