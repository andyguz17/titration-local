# Analysis versions

Slug: `analysis-versions` · Created: 2026-10-23 · Branch: `feat/analysis-versions` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`

## Request

`/analyze analysis-versions`: the feature brief `docs/modules/02-analysis/analysis-versions/brief.md`. Save version with a message over the code on screen, History with what changed per block and the code diff on demand, open a version read-only, Restore with confirmation, the Publish page with its checks and what goes out, Deprecate, the lifecycle badge and the Deprecated banner. Published versions readable by other services. Added during the briefing: a one-line summary of each block's change written by the Assistant, computed once per version and stored with it.

## Understanding

Today an analysis has no history: edited code lives only in the browser, Save version and Publish are disabled with "Arrives with versions", and the lifecycle badge shows a field nobody moves. When this is done, the person presses Save version, writes what changed and gets a numbered version (0.1, 0.2, …); History lists the versions and, for each, says block by block what changed, in facts the service computes and in one sentence the Assistant writes a few seconds later; the code that changed is one click away on every row. A version can be opened read-only or restored, which makes a new version so nothing is lost. Publish shows five checks and what goes out since the last published version, creates the next whole version (1.0, 2.0) and marks the analysis Published; a published analysis opens as a Document. Deprecate retires the analysis read-only behind a banner that names the date and the person. Nothing is saved on its own: the person saves, and the head says so until they do.

## Scope

In:
- Save version from the head: a message box in place, the code on screen becomes version x.(y+1) (first version 0.1); the head and the editor stop saying "Unsaved changes" / "Code is not saved yet".
- History segment in the views line: versions newest first with a Working copy row; the selected version with what changed per block (facts such as "Code changed · +2 −1 lines"), the Assistant's sentence when ready, "Show the code that changed" on every changed row; Open read-only; Restore with an in-place confirmation box.
- Restore creates a new version with the chosen version's content, message "Restored from x.y", and discards unsaved changes on screen after the confirmation.
- Publish page: five checks on the left (Working copy saved, Last run succeeded, Outputs exist in the last run, Clinical drafts reviewed, Views available), what goes out since the last published version on the right, a message, "Publish N.0" disabled with its reason until every check passes. The head keeps only the badge and Ask (pending row 22).
- Lifecycle with three states, Draft → Published → Deprecated; Validated and Hook-enabled removed from the service, the web and the badge map. The badge in the head and the library status.
- Deprecate as a quiet link on the Publish page with an in-place confirmation; the deprecated analysis is read-only (Save version, Publish, Run and Restore absent; scheduled runs stop) and every view shows the banner "Deprecated on <date> by <who>".
- A published analysis opens as a Document by default; a draft opens in the Editor.
- Versions readable by other services: `GET /analyses/{id}/versions` and `/versions/{number}` with blocks and the runs of that version; runs record the version number they ran.
- The Assistant stores prompts and runs one without a conversation (`POST /prompts/{id}/run`); Titration asks it in the background after each saved version for one sentence per changed block, with a configuration switch on by default, and stores the sentences and the tokens used with the version.

Out:
- Autosave of code to the server: the person chose explicit saves only; the browser copy and the leave prompt stay as they are (pending rows 94 and 102 close with this feature).
- Minor / Major: removed from Publish; two-part numbers make it meaningless (pending row raised).
- A "Replaced by" link on the Deprecated banner and re-enabling a deprecated analysis: later issues (pending row raised).
- The Admin switch per Organization and the AI consumption page: Admin (pending rows raised); here the switch is service configuration.
- `prepare_publish` and `prepare_restore` proposals in the Conversation: `analysis-assistant`.
- The activity log in History (pending row 14) and the in-place Delete block confirmation (row 96).
- Changing the Working copy row into a server-side autosaved copy (the artboard's "Autosaved 1 min ago" text goes away; pending row raised).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Does the working copy autosave to the server? | No. Edited code stays in the browser with the existing leave prompt; Save version sends the code on screen. "Unsaved changes" means "not saved as a version". The UI-state autosave is a separate issue | The person wants no involuntary or invisible saves |
| 2 | How are versions numbered and what does each button create? | Two numbers x.y. Save version → x.(y+1), first version 0.1. Publish → (x+1).0 marked Published. Seeds renumbered (published samples get 1.0) | Two numbers are enough for a non-developer; one list of versions |
| 3 | Minor / Major on Publish? | Removed. The right side shows the version that goes out, what publishing means, what goes out since the last published version, the message and the button | Nothing left to decide once publishing always bumps the first number |
| 4 | What does Restore do? | Creates a new version with the chosen version's content, message "Restored from x.y", and discards unsaved changes on screen; the confirmation box says so | Matches the artboard footer: nothing is lost |
| 5 | Which publish checks? | Working copy saved (web, from its own state and the latest version), Last run succeeded (last run of the latest saved version), Outputs exist in the last run, Clinical drafts reviewed, Views available. No "Tests pass", no value sets, no "Parameters have defaults" | Only checks with a real mechanism; nothing simulated |
| 6 | Which lifecycle states exist? | Draft → Published → Deprecated. Validated and Hook-enabled removed from code; "validated" is a condition the Publish page shows, not a state | Validated changes on its own and is undrawn; hooks no longer depend on analyses (row 39) |
| 7 | Where is Deprecate and what does the banner say? | Quiet link on the Publish page, confirmation in place; banner "Deprecated on <date> by <who>", no replacement link | Keep it simple; replacement is a later issue |
| 8 | What does "what changed" say per block? | Facts the service computes once at save and stores with the version (Added · N lines, Code changed · +A −R lines, Text changed · N paragraphs, Title changed, Moved from P to Q, Added to / Taken out of the Document), and one sentence from the Assistant stored once it arrives; "Show the code that changed" on every changed row | Generic, never hard-coded per analysis; computed once, never per visit |
| 9 | Is the AI summary in this feature? | Yes, as the last epic, with a configuration switch on by default until Admin exists. Haiku 5.5 is enough for one factual line per block | The person wants it connected now; cost is cents per version |
| 10 | Who calls the model? | Titration calls the Assistant's new `POST /prompts/{id}/run` in the background; the Assistant keeps a `prompts` table and the only model key; the web does not participate | One key, one prompt store to reuse; the version is the truth and lives in Titration |
| 11 | What can be done with a deprecated analysis? | Read only: Document by default, Editor and History readable, Runs readable; Save version, Publish, Run, Restore absent; writes answer 409; scheduled runs stop. No re-enable here | "Retired" must mean something; it will be used rarely |
| 12 | Can a stored diff go stale? | No: versions are immutable and never deleted; Restore creates a new version; a change to the diff format is a code change with a migration | Stated as a constraint in the service tickets |

Given by the repo, not asked: no roles yet (row 97), every action present; Open read-only is the Editor in a read-only state (ui skill: same page in another state); the Publish head keeps badge and Ask (row 22); "Save version", never "commit" (row 9); Conversation, never "chat" (row 42); CDS Hooks does not pin a version (row 39), the versions API exists for Report; a run records the latest saved version number at the time it runs (null before the first save) and keeps the code it executed per block.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | Versions schema and use cases, structural diff, restore, lifecycle to three states, publish checks, publish, deprecate, the summary worker and the Assistant client | `services/titration/README.md`, `.agents/skills/backend/SKILL.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `0011-postgresql-for-service-persistence.md`, `0014-titration-service.md`, `0015-openapi-contract.md`, `0019-analysis-execution-engine.md`, `services/titration/Titration.Application/Transforms/SaveTransformVersion.cs`, `services/titration/Titration.Infrastructure/Database/Migrations/` |
| `services/assistant` | The `prompts` table and `POST /prompts/{id}/run` | `services/assistant/README.md`, `.agents/skills/backend/SKILL.md`, `services/assistant/migrations/0005_commands.sql`, `services/assistant/src/conversation/` |
| `packages/ui` | The in-place confirmation box; the lifecycle badge states | `.agents/skills/ui/SKILL.md`, `packages/ui/src/components/lifecycle-badge/`, `packages/ui/src/components/diff/`, `packages/ui/src/index.ts` |
| `apps/web` | Save version, History, read-only Editor, Restore, Publish page, badge, banner, Document default | `apps/web/README.md`, `docs/design/modules/02-analysis/brief.md` (points 3, 7, 13, 14), `docs/design/mockups/analysis/History.dc.html`, `Publish.dc.html`, `apps/web/src/pages/analyses/`, `apps/web/src/pages/transforms/TransformVersions.tsx` |
| `apphost/` | Titration reaches the Assistant when it is enabled | `apphost/README.md`, `.agents/skills/aspire-apphost/SKILL.md` |
| `docs/` | Pending rows, feature status, service READMEs | `docs/design/05-pending.md`, `docs/modules/02-analysis/README.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-versions-in-the-service` | Versions persist: save from the code on screen with the structural diff, list, read with the diff, restore as a new version, runs record the version | 4 |
| `02-history-segment` | Save version in the head, the History segment with its states, Open read-only, the confirmation box, Restore | 5 |
| `03-publish-and-deprecate-in-the-service` | Three lifecycle states, the publish checks and what goes out, publish, deprecate with read-only enforcement | 4 |
| `04-publish-page-badge-and-banner` | The Publish page, Deprecate with its banner and read-only views, the badge, Document by default | 3 |
| `05-ai-summary-of-changes` | The Assistant's prompt store and single-run endpoint; Titration asks for and stores the summary in the background | 2 |

## Design gaps recorded

Rows 106 to 113 of `docs/design/05-pending.md`: Minor / Major removed from the Publish artboard; Validated and Hook-enabled removed from the product map ("validated" as a tag idea); History's summary-pending state, per-block facts and the diff control on every row; the Working copy row without "Autosaved"; the Deprecated banner undrawn; the AI summary switch per Organization in Admin; the AI consumption page in Admin; re-enabling a deprecated analysis. Row 16 stays open (Restore and Deprecate confirmation boxes undrawn; built as the in-place box the ui skill fixes). Rows 94 and 102 close with this feature.

## Open questions

None. The briefing does not end with open questions.
