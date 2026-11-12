# Report assistant: the Assistant writes as a person would

Slug: `report-assistant` · Created: 2026-11-12 · Branch: `feat/report-assistant` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/report-assistant` · Slot: 1 (web 5274, titration 5262, assistant 3100, mcp 5260, hfs 5270)

## Request

`/analyze report-assistant`: the feature brief `docs/modules/03-report/report-assistant/brief.md` of the Report module (the Assistant drafts the report). The brief was rewritten on the branch with the decisions below; that file is the first "Read first" item of every ticket.

## Understanding

On a report, Draft with assistant puts a Plan in the Conversation and nothing is written until the lead approves it. Then the Assistant writes each section in the page, the way the keyboard would, with numbers, tables and figures placed from the run, and what it writes stays as unsaved changes. There is no proposal to accept per section. The Assistant reads the report and its run through the queries the page uses, says so when a number is not an output of the run, and can be asked about a selected phrase, number, table or figure. Report stops saving by itself, so that Report and Analysis handle unsaved work the same way; the save control itself comes with issue #210.

## Scope

In:
- Report without automatic save: unsaved changes with the Analysis block head and leave guard.
- Report queries as read-only tools of the Assistant; the Editor and the Document as page kinds with guides; the report as context chip; the "not an output of this run" answer.
- A Plan step may be a section; the page tools of a report (read, select a section, set its text); Draft with assistant; the row "Writing · step N of the Plan".
- Report selection kinds in the Editor and the Document, their starters in the catalog, Ask about it on a number, the ✦ N marker on sections shared with Analysis.

Out:
- Saving a report (issue #210); until then a report's text does not survive a reload. Accepted by Andy.
- Add section and Ask to add (issue #209).
- The mark on a number without a source (`report-review-and-approval`, pending row 197).
- A proposal per section, `propose_sections`, `propose_binding`, `get_output`, `validate_report`: dropped.
- Comment on a selection, Compare with the newer run, roles.
- Any release.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Does each section arrive as a proposal with Accept, as the Report board drew, or does the Assistant write after one approval, as in Analysis? | As in Analysis: Approve plan is the only confirmation, then it writes in the page. What is not liked is fixed by asking again or by hand. | Andy: one standard; two modules never reach the same thing in two ways; confirming each section after the Plan is confirming twice and makes work slow. |
| 2 | Report saves by itself and Analysis does not; what happens to text the Assistant replaces? | Report stops saving by itself: unsaved changes, the Analysis head and leave guard. No restore control, no temporary save. The save control stays "Later" until issue #210. | Andy: the person has full control of saving; nothing temporary is built for what a later feature brings; it is fine that this version cannot save. |
| 3 | Does the Assistant get tools a person does not have (`get_output`, `validate_report`)? | No. It does what a person can do, through the same paths: it reads what the page reads; "only outputs of this run" is already the product's rule. | Andy: logic bound to the agent biases its behaviour; the fewer specific rules the better. |
| 4 | Does a number without a source block sending or approving? | Never. It is made known with its own underline; a link counts as a source. Built with `report-review-and-approval`; briefs aligned now. | Andy: that is a business judgement the team makes in review; the product makes it known. |
| 5 | Ask to add | Stays "Later": a person cannot add a section yet (issue #209). | Same rule as 3. |
| 6 | Undrawn states | Decided on the proposal canvas "Report · proposal 2026-11-12 · the Assistant writes" and folded into Report canvas v17, brief v4: the Plan card on `Create-Empty`, `Plan-Writing`, `Plan-Done`, `Select-Phrase`, `Select-Number`; "Unsaved changes" shown as an Analysis block shows it; `Editor-Proposal` removed. | Andy approved the five boards and the list of changes. |
| 7 | What does Explain on a number answer? | Two short lines on what the number is, then its sources. Never a paragraph. | Andy: the strip only says where it comes from; the explanation must be very concise. |
| 8 | Which bar on a Report selection? | Ask only; Comment arrives with the review feature. | Drawn so on the approved board. |

Givens taken from the repo, not asked: the Plan rules (1 to 8 steps, no Pause, Stop in the composer, "Stopped after step N of M" with Continue, nothing undone); starters per selection kind live in the service catalog; a selection is anchored by its id and the marker counts Conversations per anchor; logs carry ids only; knowledge lives in `.agent` files.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `apps/web` | No automatic save, leave guard, page kinds and report chip, page tools, Draft with assistant, selection kinds, marker | `docs/design/modules/03-report/brief.md` (v4), `.agents/skills/ui/SKILL.md`, `apps/web/src/pages/reports/`, `apps/web/src/pages/analyses/` (the patterns to share), `apps/web/src/shell/clientTools.ts`, `apps/web/src/stores/selection.ts` |
| `services/assistant` | Page kinds and guides, `section` Plan steps, the data-profile rule only for block plans, the writing skill, commands and starters | `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, `services/assistant/.agent/README.md`, `docs/decisions/0018-*.md`, `docs/decisions/0020-*.md` |
| `services/mcp` | Three read-only Report tools | `services/mcp/README.md`, `services/mcp/Titration/RunTools.cs` |
| `packages/ui` | The Plan step target "Section N" if the component needs it; the shared marker | `packages/ui/src/components/plan/`, `packages/ui/src/components/selection-ask/` |
| `docs/` | Done by the analyst on the branch (commits `5b64424d`, `5d11a78d`): Report brief v4, canvas v17, pending rows, feature briefs, roadmap. Ticket `03/01` amends ADR 0018 | `docs/design/05-pending.md` rows 195 to 197 |

`services/titration` is not touched.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-unsaved-changes` | Report keeps what is typed as unsaved changes and asks before leaving | 2 |
| `02-assistant-knows-the-report` | Ask on a report: the Assistant reads it and its run, with sources, and says when a number is not an output of the run | 2 |
| `03-assistant-writes-under-a-plan` | Draft with assistant: a Plan, one approval, sections written in the page as unsaved changes | 3 |
| `04-ask-about-a-selection` | Ask on a phrase, a number, a table or figure; starters by kind; the ✦ N marker | 3 |

## Design gaps recorded

Rows added to `docs/design/05-pending.md` on the branch: 195 (Report save, issue #210), 196 (Add section and Ask to add, issue #209), 197 (a number without a source is marked and never blocks; the boards `Approve` and `Editor-Changed` still draw the block). Row 42 closed for Report; row 114 noted.

## Notes for `/execute`

- A fresh slot's HFS is empty: load the FHIR sample right after `stack.py report-assistant up`, before any validator, or runs fail and no report can be created.
- Most validations need the real Assistant (the Anthropic key from `secrets/secrets.json` through `stack.py`). They judge events and page state, not wording. Run the Assistant validators a few at a time: each drives its own browser and its own report.
- A report's text is never saved: no validation reloads the page except where it says so.
- Build `@helios/ui` before browser validations (the web serves its `dist`).
- Parallel tracks are possible: epic 01 (web), ticket `02/01` (mcp) and ticket `03/01` (assistant) share no files.
- The proposal canvas https://claude.ai/artifact/Mca4EVdoAt4YSEHnX6vXPt is to be deleted by Andy; the Report canvas is already v17.

## Open questions

None. The briefing does not end with open questions.
