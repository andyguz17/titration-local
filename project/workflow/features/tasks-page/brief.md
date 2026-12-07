# The Tasks page in the conversation-first design

Slug: `tasks-page` · Created: 2026-11-23 · Branch: `feat/tasks-page` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` · Slot: 2

## Request

`/analyze tasks-page`: the feature brief `docs/modules/07-tasks/tasks-page/brief.md` (module `07-tasks`, depends on `shell-frame`, merged in #369). The folder of the feature of the same name built for the earlier design (PR #204, closed 2026-11-12) is `features/tasks-page-2026-11`.

## Understanding

The Tasks page that exists is brought to the conversation-first design without losing what it can do. The head, the rows and the detail read as the artboard draws them, and a task can quote the passage it comes from and open the report at that section. What the artboard does not draw and works today stays: creating and editing a task by hand, three states, the done band, the page's empty, loading and error states. The list is the tasks of the person of the session; there is no Mine and no Team until people exist.

## Scope

In:
- The head of a list page: "Tasks" and one sentence; the Mine and Team line goes
- Rows: the task, "person · due date" or "no due date", the state as a tag
- The detail: "Created by … · when", Ask the Assistant, Details (For, Due, Status, From)
- "Where it comes from": the quote, the name, "Kind · section · version", "Open at this passage"; "Open" without a quote; nothing without a reference
- The task reference keeps `quote` and `section` (service, contract, the Assistant's task tools)
- A report opens at the section named in the link, as a draft and as a document
- ROADMAP, the manual testing matrix and the READMEs

Out:
- Mine, Team, other people as assignees: identity does not exist (pending row 234); the owner said not to plan it
- Creating a task from the conversation, a number or a passage: `tasks-from-conversation`, `tasks-from-report`
- Marking the exact passage inside the report (pending row 241)
- Redrawing what the artboard leaves out (pending rows 239, 240)
- A conversation page: Ask the Assistant opens beside the page as today
- The bell, Home and the Ask bar's task rows: unchanged
- Email (pending row 216)

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | The artboard draws no New task: is creating by hand removed? | It stays | The owner: a task must be creatable by hand, without the Assistant; the artboard probably left things out |
| 2 | Edit, In progress and Team are not drawn: which stay? | Edit stays; the three states Open, In progress, Done stay with today's control; Team goes | The owner's answer; the control covers the artboard's "Mark as done" |
| 3 | Who is in the list: the Organization with a Mine filter, or the person? | The person of the session only; no Mine | The owner: team work comes later and is not planned until identity exists |
| 4 | "Where it comes from": build the quote now or with `tasks-from-report`? | Now: quote, section and the button | The owner chose it; until a page creates such a task it is verified through the service |
| 5 | What exists and is not drawn (done band, Reopen, Activity, empty, loading, error, Point at in the form, Ask bar rows) | Stays as it works; one pending row for the redraw | The owner's rule: the mockup is a guide, undrawn functionality is not missing functionality |
| 6 | A task that points at nothing | No "Where it comes from"; pointing it at something is done in Edit | Feature brief, scope |
| 7 | The longer text of a task, now that "Details" names For, Due, Status | A paragraph under the head, no heading | The analyst's reading; recorded in pending row 239 |
| 8 | The bell's count | Unchanged: the person's tasks that are open or in progress | Row 238 corrected in place |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | `quote` and `section` on the task reference, migration, OpenAPI | `.agents/skills/backend/SKILL.md`, ADR 0014, ADR 0015, `services/titration/README.md` |
| `services/mcp` | The task tools accept and return them | `services/mcp/README.md`, `services/mcp/Titration/TaskTools.cs` |
| `packages/ui` | The quoted passage part; the task row | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, ADR 0012 |
| `apps/web` | The Tasks page (`src/pages/tasks/`), the report's default and document pages | `docs/design/modules/07-tasks/brief.md`, `docs/design/mockups/conversation-first/project/Tasks.dc.html`, `apps/web/README.md` |
| `docs/`, `ROADMAP.md` | Roadmap, matrix T9, READMEs | `docs/modules/07-tasks/README.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-task-passage` | A task keeps the quote and the section it points at | 2 |
| `02-task-list` | The head and the rows of the artboard | 2 |
| `03-task-detail` | The detail, Where it comes from, Open at this passage | 4 |
| `04-docs` | The documents describe the page that exists | 1 |

## Design gaps recorded

Committed on `feat/tasks-page` (0297cba1): rows 239 (what T3 does not draw and stays), 240 (Activity or Notes), 241 (the exact passage) added to `docs/design/05-pending.md`; row 238 corrected in place (the bell counts the person's tasks). The module brief's Decision log has a row dated 2026-11-23, and the feature brief and the module README say `planned (feat/tasks-page)`.

## Notes for /execute

- `tasks.sh` in this folder is the validators' helper (slot 2 ports); its `new` takes an optional reference JSON, which now may carry `quote` and `section`.
- Tasks have no delete: teardown marks test tasks done. The draft report of validation 03/04 stays.
- The Tasks page's web tests live under `apps/web/src/shell/` (`TaskDetail.test.tsx`, `TasksNavigation.test.tsx`, …); several assert the words this feature changes.
- Another feature being analysed today (`conversation-page`) may also add rows from 239 in `05-pending.md`: expect a renumbering when merging `main`.

## Open questions

None. The briefing does not end with open questions.
