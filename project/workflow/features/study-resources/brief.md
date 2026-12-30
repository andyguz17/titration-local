# Study: what the Assistant made and used, and open flags

Slug: `study-resources` · Created: 2026-12-22 · Branch: `feat/study-resources` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/study-resources` · Issue: #780 · Slot: 2

## Request

GitHub issue #780, "Study: show the views and SQL queries a Conversation made, used and reused, and when". Study shows what the Assistant did in a Conversation as questions, steps, waiting time and context. It does not show the views, the SQL queries and the SQL views the Conversation made, used and used again. We want to study that: when each was made, when it was used, whether it already existed, and how often the Assistant makes a new one where an existing one would have served. Design first (no board drew it), then the build.

Added by the owner during the briefing (2026-12-22): figures for each existing view (where it is referenced, how many times, in which situations); and flags that are not a fixed list: a person flags by hand and an agent flags through the connector with the same capability as the person, with no job on the server. Both are built in this issue, not in one of their own ("if we delegate it, it may be forgotten").

## Understanding

On the page of a Conversation a developer sees, in two groups, what the Assistant made there and what it used that was already there, and beside them everything it did with them in order, question by question, in plain words; each line leads to its step. The steps of a question say what they touched. The first page of Study lists what was made and used in the period and opens a page for one view or calculation across Conversations. What needs attention is one list in which fixed rules, agents and people all leave flags, each saying who found it; an agent connected to Study can flag, remove a flag and mark a Conversation reviewed.

## Scope

In:
- The record keeps a moment for each thing done with a view, a SQL view, a calculation or a SQL query, with whether it was already there.
- The reads, the export and the connector answer them; a new read for one view or calculation across Conversations.
- Three new fixed rules: made what was there, made and never used, ran the same again.
- Flags by an agent (connector) and by hand (web), with free kinds; remove a flag; mark a Conversation reviewed.
- The four pages of Study as the boards draw them.
- The boards, the briefs, the roadmap row and the amended ADR 0052.

Out:
- Changing how the Assistant decides to make or reuse a view (the issue: that is what the page is for studying).
- A model that reviews from the server or a scheduled review (owner: the agent has the same capability as the person; no job).
- Rebuilding moments for records made before this feature (everything stored is wiped on deploy).
- Editing or deleting a view or a calculation from Study.
- Authentication of the connector (Study is open until accounts exist).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What counts as a thing made or used | Views, SQL views, the calculations of an analysis (SQL or Python) and the SQL queries kept from them. A loose exploratory query is a use of the view it reads, not a thing of its own. A run says whether it answered from the stored result | Owner: "anything it makes"; reuse of results is the cheapest reuse to measure |
| 2 | How the page of a Conversation shows it | Two groups in words (Made here, Already there) and the moments as a list in order by question, verb first; picking one filters the list. No marks on a line of time with a legend | Owner rejected the first drawing as hard to follow: the developer's experience comes first |
| 3 | Figures for one existing view | A page of its own across Conversations: uses by day, how it was used, what reads it, views that repeat it, Conversations | Owner asked for it in this issue |
| 4 | Flags that are not a fixed list | Three sources in one list: fixed rules, an agent through the connector, a person by hand. Kinds are free words. No model on the server | Owner: rules only find what we already knew to look for; an agent on a subscription costs no API tokens |
| 5 | A separate issue for open flags | No, built here | Owner: delegated work may be forgotten |
| 6 | Who may flag through the connector | Anyone connected, as the reads; the agent has the same capability as the person (flag, remove, mark reviewed) | Owner: "the agent has the same capability as the user" |
| 7 | "Needs attention" on the first page | One flat list, ordered by urgency then count, only kinds found in the period, no groups, no "Everything" row; the colour of the flag says the urgency | Owner: the groups suggested a predefined list and added noise |

Settled by logic (told to the owner, not asked): the lower list of the first page opens on Conversations; the same name written again is one thing changed, another name is another thing; a view repeats another when it reads the same FHIR resource and its columns are among the other's; a deleted Conversation keeps its things, moments and flags; the export carries things, moments and flags; a Conversation that touched nothing says "Made and used nothing."; flags of rules cannot be removed, the others can; an agent marks "reviewed" so the count of reviewed Conversations is true; the connector writes flags and reviews only (ADR 0052 amended); recognising a thing happens when the call is recorded, not when Study is read, because only then is "already there" certain.

## Boards approved

Proposal canvas "Study · proposal 2026-12-22" (https://claude.ai/artifact/FdjsSrrJ62wnFk5rEPfhqQ, slug `768122ea-2ce0-4cc3-9fb4-be52a78cba47`), sources in `proposal/` of this folder (`build.py`, `project/`, `shots.py`). The owner said "Vamos" to folding this list into the conversation-first canvas as its next version:

| Board | Change |
|---|---|
| `Study` | "Needs attention" as one list, marks Agent and By hand, "Show everything", the key of colours, the line of reviews; the switch Conversations / What it made and used with four figures and two groups |
| `Study-Conversation` | Section "What it made and used" with the groups and the moments in order; the mark of who found each flag; "Copy a review request" |
| `Study-Conversation-Picked` (new) | One view picked: only its moments, what it is, "Across all Conversations" |
| `Study-Conversation-Flagged` (new) | The view made and never used picked: why it is flagged |
| `Study-Question` | Steps in plain words, the line of what the step touched, the flag an agent left with Remove, "Flag this step" |
| `Study-Question-Flagging` (new) | The form of "Flag this step" open in the place |
| `Study-Resource` (new) | One view across Conversations |

After ticket `01-design-and-decisions/01-study-boards` the orchestrator publishes the conversation-first canvas and deletes the proposal canvas.

## Contract

Names follow the style of the existing Study answers; where an existing answer already has a name for the same thing, that name wins and the implementer says so in the report.

**Kinds**: `view`, `sql-view`, `calculation`, `sql-query`. On screen: View, SQL view, Calculation, SQL query.

**Verbs**: `looked` (listed or profiled what there is), `made`, `read` (its definition or source), `used` (queried, or run), `changed`, `deleted`, `failed`. On screen: Looked, Made, Read, Used, Changed, Deleted, Failed.

**Origin**: `made-here` or `already-there`; `from` is the question it was made in, or `product`, `playbook` (with its name), `assistant` (with the date), `unknown`.

**Tool answers** (ticket 02/01), added as data fields:

| Tool | Added |
|---|---|
| `titration_list_views`, `titration_get_data_profile`, `hfs_list_view_definitions` | per view: `origin`, `madeOn` when by the Assistant, `playbook` when from one, `kind` (`view` or `sql-view`) |
| `titration_create_view` | `repeats`: the name of an existing view it repeats, or null |
| `titration_write_calculation` | `made`: true when new, false when it replaced one; `reads`: views and SQL views its code names |
| `titration_run_calculation`, `titration_run_analysis_now`, runs for the box of options and for the check of a page | `fromStoredResult`; `reads` |
| `hfs_run_sql` | `reads`: views and SQL views of the Organization its SQL names |
| `titration_install_playbook`, `titration_create_page_analysis` from a playbook | `views`: each with `made` or `reused`; `calculations` brought |

**Moments** (ticket 02/02), which tool gives which:

| Tool call | Moments |
|---|---|
| list views, data profile, list view definitions | `looked` (no name) |
| `titration_create_view` | `made` the view; `failed` when refused |
| `hfs_get_view_definition`, retired `titration_get_view_profile` and `titration_get_view_sample_rows` | `read` the view |
| `hfs_run_sql` | `used` each view in `reads`; `failed` for each when the call fails |
| `titration_write_calculation` | `made` or `changed` the calculation; `failed` when refused |
| a run of a calculation | `used` the calculation and `used` each view in `reads` (note says "from the result it had" when so); `failed` when it fails |
| `titration_get_calculation_source` | `read` the calculation |
| `titration_delete_calculation` | `deleted` the calculation |
| install of a playbook | `made` each view made; `used` none |

**Read of a Conversation** gains `resources[]` (`key`, `kind`, `name`, `language`, `origin`, `from`, `uses`, `failed`, `neverUsed`, `questions[]`, `seconds`, `definition{text, asOf}`) and `moments[]` (`question`, `step`, `verb`, `kind`, `name`, `note`, `seconds`, `failed`, `resources[]` as keys).

**Read of a question**: each step gains `touched[]` (`verb`, `kind`, `name`, `origin`, `key`, `moment`, `of`).

**Read of the period** gains `resources{figures{made, reuseShare, neverUsed, madeAgain}, made[], alreadyThere[]}` (rows: `kind`, `name`, `from`, `conversations`, `uses`, `seconds`, `flag`) and `reviewed{count, of, last}`.

**Read of one view or calculation**: `GET /study/resources/:kind/:name?range=` with `figures`, `days[]`, `ways[]`, `readBy[]`, `madeAgain[]`, `conversations[]`; 404 when unknown. Connector tool `study_get_resource`.

**Flags**: `POST /study/flags` (`conversation`, `question?`, `step?`, `resource?`, `kind` 1-80, `urgency` `urgent|watch|note`, `note` up to 600, `by{type: person|agent, name}`) 201; `DELETE /study/flags/:id` 204 or 404; `POST /study/reviews` (`conversation`, `by`, `summary?`) 201. Connector tools `study_add_flag`, `study_remove_flag`, `study_mark_reviewed`.

**What needs attention**: one list of rules and flags; each entry has `foundBy` (`rule`, `agent`, `person`) and, when not a rule, `name`, when, `note`, `id`. Rules added: `made-what-was-there`, `made-never-used`, `ran-the-same-again`, all Note.

**Web**: the pick of a thing on the page of a Conversation is `thing=<key>` in the address; the page of one view or calculation is `/study/things/:kind/:name`.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/mockups/conversation-first`, `docs/design/modules/13-study`, `docs/modules/13-study`, `ROADMAP.md`, `docs/decisions/0052` | Boards, briefs, roadmap row, amended decision | `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/design-brief/SKILL.md` |
| `services/mcp`, `services/titration` | Tool answers say what they made, replaced, reused and read | `services/mcp/README.md`, `services/titration/README.md`, `.agents/skills/backend/SKILL.md`, ADR 0037, 0038, 0040 |
| `services/assistant` | Moments in the record, reads, export, rules, flags, connector | `services/assistant/README.md` (Study record, Study), `services/assistant/src/conversation/` (`study-reader.ts`, `read-study-*`, `study-insights`, `study-connector`, `export-study-conversation`, `infrastructure/postgres-study-*`), ADR 0052, 0011, 0018 |
| `apps/web` | The four pages and the actions | `apps/web/README.md` (Study page), `apps/web/src/pages/study/`, `apps/web/src/services/assistant/assistant.contract.ts`, `.agents/skills/ui/SKILL.md`, `docs/design/modules/13-study/brief.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-and-decisions` | Boards in the repository, feature brief, roadmap row, ADR amended | 2 |
| `02-record-resources` | The record keeps a moment for each thing done with a view or a calculation | 2 |
| `03-reads` | The reads, the export and the connector answer what was made and used | 5 |
| `04-resource-rules` | Three new fixed rules | 1 |
| `05-open-flags` | Flags by an agent and by hand, remove, mark reviewed | 3 |
| `06-screens` | The pages of Study as the boards draw them | 5 |

## Design gaps recorded

Rows 375 to 379 of `docs/design/05-pending.md` (first commit of `feat/study-resources`): the page of one calculation or SQL query and of a view made by the Assistant (only a view of the product is drawn); a run answered from the stored result; the states of "Flag this step" (a field missing, saving, failed) and of "Copy a review request" after the click; the narrow window for the new sections; the first page's list "What it made and used" with nothing in the period.

## Open questions

None. The briefing does not end with open questions.
