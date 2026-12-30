# The studio: make a playbook

Slug: `playbook-studio` · Created: 2026-12-09 · Branch: `feat/playbook-studio` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/playbook-studio` · Slot: 6 · Issue: #388

## Request

`/analyze playbook-studio`: the feature brief `docs/modules/12-playbooks/playbook-studio/brief.md` (roadmap feature 6, issue #388).

## Understanding

An expert turns what they know about a topic into a playbook without writing how it works. From an analysis (Save as playbook) or from nothing (New playbook) the conversation enters the studio: the panel on the right becomes a playbook draft with a strip of pieces (the Guide, analyses, reports) and the views Page, About and Source. The Assistant drafts the Guide and marks in place the questions only the expert can answer; the expert answers in the conversation. When no question is open and every piece runs, Publish puts the playbook in the Organization's catalog and installs it in the same step.

## Scope

In:
- Save as playbook on an analysis made by the Assistant with no playbook: the same conversation enters the studio with that analysis as a piece.
- New playbook on the Playbooks page: a new conversation in the studio with only the Guide.
- The line under the composer while the studio is on: "You are making a playbook. Nothing is published until you choose Publish."
- The draft in the panel: the strip of pieces, the views Page, About and Source, the Try it tab shown disabled, Publish, the Discard bin, Close.
- Pieces: an analysis (previewed with the Organization's data; a choice added by asking carries the mark of a new component from `analysis-versions`), a report (its sections, which analysis fills each, the author's parts as marked slots). Adding and removing a piece by asking.
- The Guide, drafted by the Assistant when asked: When to use it, Definitions, How to read the result, What it does not cover, Examples; each section says whether it was written from the pieces or waits for the expert; questions marked in place; answers given in the conversation change the Guide and are marked Changed.
- Source: the files of the playbook, read-only, with the working notes; Download gives the playbook as one file.
- About: name, what it is for, what is inside, the questions it answers, the choices people get, what it needs from the data (worked out, checked against this Organization), who can install it (this Organization).
- Drafts on the Playbooks page: in the same list, marked Draft, with a Drafts filter and Continue.
- Discard: the bin at the top right of the studio with a confirmation in place, and by asking the Assistant.
- Publish: for this Organization; off while there is no analysis, the Guide is not written, a question is open or a piece does not run; published and installed in one step; the conversation leaves the studio.

Out:
- Try it (`playbook-try-it`); its tab is drawn disabled (paint disabled until live).
- Versions after the first and updating (`playbook-update`).
- Editing a published playbook (pending row 226).
- Publishing for every Organization from the product: there is no other Organization and no identity yet (pending rows 226, 234, new row).
- A pull request opened by the product: reaching the repository is Download plus a pull request by hand, for now.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Who is a playbook published for? | Always for this Organization. No "Everyone on Titration" choice on screen, not even disabled. About shows "Who can install it: Northgate Health" with the hint "A playbook made here is for this Organization." | Owner, 2026-12-09: there are no other Organizations for now; to revisit when several are handled. ADR 0038 already says an Organization-made playbook is visible to its Organization only. |
| 2 | Where does a draft live when the expert leaves? | In its conversation (reopening the conversation shows the studio as it was) and also on the Playbooks page, in the same list as the catalog, marked "Draft", with a "Drafts" filter. Its detail has Continue, which opens the conversation. The Library never lists drafts. | The expert does not have to remember which conversation it was. |
| 3 | How does a playbook made in the studio reach Git (a native playbook for every deployment)? | Download in Source gives the playbook as one compressed file with exactly the files a native playbook has (`playbook.json`, `guide.md`, `working-notes.md`, `requirements.json`, `analyses/`, `views/`, and its reports). Someone at Helios unpacks it under `services/titration/playbooks/<id>/` and opens the pull request. Everyone sees Download. | Owner: fine for now, will change. No identity exists to tell Helios apart; no GitHub credentials in the product. |
| 4 | May a playbook be published with questions for the expert still open? | No. Publish is disabled while any question is open; About shows the note "Publish is off: N question(s) for you is/are still open in the Guide" with "Go to the Guide". The expert can answer "does not apply" or ask the Assistant to drop the question. | The Guide is what the Assistant reads at the next use; an open question is missing judgement, and a published playbook cannot be edited in this feature. |
| 5 | What does New playbook do? | It opens a new conversation in the studio with no pieces: the strip shows the Guide and "Add an analysis or a report", the panel says "No pieces yet" / "Ask for an analysis in the conversation. It shows here as the first piece." The first analysis asked for is born as a piece. The draft is on the Playbooks page from that moment. | The brief counts New playbook in scope. |
| 6 | How is a piece removed? | By asking in the conversation; no control on screen. The Assistant removes it and brings the Guide and the working notes in line. When a report uses the analysis being removed, the removal is refused with that reason, and the Assistant explains it and asks whether to correct the report too. | Everything in the studio changes by asking. Owner added the question about the report. |
| 7 | What happens on Save as playbook? | The same conversation enters the studio: no navigation, the panel shows the strip with the Guide and that analysis, the line under the composer appears, a line in the conversation says a playbook is being made. One draft per conversation at most. | The conversation holds the context of how the analysis came to be, which the Guide is written from. |
| 8 | What happens right after Publish? | Published and installed in one step. The playbook is in the catalog as installed, its questions are on Start, Remove works as for any playbook. The conversation leaves the studio: the line under the composer goes, a line says "Published for <Organization> and installed · version 1.0.0" with the link "See it in Playbooks", both written by the web (Publish starts no Assistant turn); the panel shows "Installed" in place of Publish and no bin. If the Organization's data misses a requirement, it is published and not installed, and the catalog says what is missing, as today. | About already checked the requirements against this same Organization. |
| 9 | How is a draft discarded? | By asking the Assistant (it confirms in the conversation), and with a bin icon at the top right of the studio, beside Close, in every view, with a confirmation in place under the header: "Discard this playbook?" / "The Guide and the working notes are deleted. The analyses and reports stay in this conversation." / Cancel, Discard. After it the draft leaves Playbooks and the conversation is an ordinary one; its analyses and reports remain. Deleting the conversation deletes its draft. | Owner asked for a physical control: "simply a bin at the top right". |

Givens, settled by the repository or by logic (not asked):

- A report is always filled from an analysis, so a playbook with only a report does not exist: the analysis a report reads is a piece too, and Publish needs at least one analysis (closes pending row 235).
- An Organization-made playbook is stored in titration's database with the files of ADR 0038's format, scoped to its Organization; the catalog lists the native playbooks plus the Organization's own (closes row 274; ADR 0038 is amended in the same pull request). Everything stored is wiped on deploy; no migration of older content.
- Requirements are worked out on the server from what the pieces read (their views and calculations) as FHIR `DataRequirement`, never typed, and checked with the existing requirements check.
- A Guide never drafted blocks Publish (`no_guide`): a playbook does not exist without its Guide.
- The playbook's topic (what the catalog row shows, e.g. "Patient safety") is written by the Assistant with `titration_write_playbook_about`; it is not a field of About and may be empty.
- One package builder (ticket `04-guide-and-source/04`) makes the playbook's files in the full native format, view-name prefix included; Download and Publish both use it, and Publish installs through the existing install path.
- Shared contract: routes under `/playbook-drafts`, 404 `draft_not_found`, 409 `draft_published`, publish gates in order `no_analysis`, `no_guide`, `open_questions`, `piece_does_not_run`, `name_taken`; the draft opens at `?playbook=<draftId>&view=about|source&piece=<pieceId>&file=<path>`.
- Copy no board draws is marked "derived" in the specs and listed at the end of each `epic.md`; the committer raises those as pending rows with the pull request.
- The first publish is version 1.0.0. A name already in the Organization's catalog (native or own) is refused with a message.
- The Guide is not edited by hand; it changes by asking. "Changed" marks what the last turn changed. In About, Name, What it is for and the questions can be edited in place, as `Studio-About` draws.
- Publish fails: "Could not publish" / "Nothing was published. The draft is as you left it." / Try again. A piece that no longer runs: a note on the piece, "This analysis no longer runs", and Publish off until it is fixed by asking.
- How the Assistant words its messages in the studio is its judgement; tickets decide tools, data and context only.
- No seeded Titration data: validations make their analyses and drafts through the product.
- Organization scoping on every query; no role check exists for playbooks today and none is added (one predefined person, row 234).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/mockups/conversation-first/` | Ten boards from the proposal folded in; the Studio boards corrected | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`, `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/proposal/build.py` |
| `docs/design/modules/12-playbooks/brief.md`, `docs/modules/12-playbooks/`, `docs/design/05-pending.md`, `docs/design/03-artifacts.md`, `docs/decisions/0038-playbooks-as-files-in-titration.md` | Decisions, artboards table, pending rows, ADR amendment | `.agents/skills/design-brief/SKILL.md` |
| `services/titration` | Draft store, pieces, Guide, working notes, derived requirements, Publish, catalog join, Download | `.agents/skills/backend/SKILL.md`, `services/titration/README.md` ("Playbooks"), `services/titration/Titration.Application/Playbooks/`, `services/titration/Titration.Infrastructure/Playbooks/`, `services/titration/Titration.Api/Playbooks/PlaybooksEndpoints.cs`, `services/titration/playbooks/README.md`, `.agents/skills/playbook-authoring/SKILL.md` (format reference) |
| `services/mcp` | Studio tools for the Assistant | `services/mcp/README.md`, `services/mcp/Titration/PlaybookTools.cs`, `PageAnalysisTools.cs`, `PageReportTools.cs` |
| `services/assistant` | Studio state in the turn context, the studio skill, item sources | `services/assistant/README.md`, `src/conversation/infrastructure/system-prompt.ts`, `installed-playbooks.ts`, `item-sources.ts`, `.agent/agents/assistant.md`, `.agent/skills/` |
| `packages/ui` | The strip of pieces, a Guide section with status and a question in place, the Changed mark, an About field | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `packages/ui/src/components/` (`piece-line`, `requirement-line`, `file-tabs`, `artifact-panel`, `orb`, `markdown-source`) |
| `apps/web` | Save as playbook, the studio in the conversation, drafts on Playbooks, the views, Publish | `apps/web/README.md`, `apps/web/src/pages/conversation/` (`AnalysisPanel`, `ReportPanel`, `ArtifactPanelParts`, `AnalysisSource`), `apps/web/src/pages/playbooks/`, `apps/web/src/shell/artifactLinks.ts`, `AssistantTurnArtifacts.tsx`, `useOpenByItself.ts`, `apps/web/src/services/titration/openapi.gen.ts` (generated, ADR 0015) |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-to-repo` | The proposal's boards and the briefing's decisions are in the repository and on the canvas | 1 |
| `02-studio-and-draft` | Entering the studio from an analysis or from nothing; the draft kept, found again on Playbooks and discarded | 5 |
| `03-pieces` | Analyses and reports as pieces of the draft, added and removed by asking | 3 |
| `04-guide-and-source` | The Guide with its questions and answers; Source with the working notes and Download | 4 |
| `05-about-and-publish` | About with worked-out requirements; Publish for the Organization, installed in one step | 3 |

## Design gaps recorded

Decided in the proposal canvas "Playbooks · proposal 2026-12-09" (https://claude.ai/artifact/AciK22oyNs7FJPYNTwvGsR; sources in `proposal/`), folded in by epic 01 and deleted after it: Publish off with its reason, published, Publish failed, a piece that no longer runs, the draft on Playbooks, New playbook with nothing yet, the Discard bin and its confirmation, Download in Source.

Rows of `docs/design/05-pending.md` (first commit of `feat/playbook-studio`): 227, 235 and 274 closed; 226 narrowed; new rows 295 (publishing for every Organization, when several exist), 296 (how a studio-made playbook reaches the repository after Download), 297 (states of the studio no board draws: the draft loading, the studio unavailable).

## Open questions

None. The briefing does not end with open questions.
