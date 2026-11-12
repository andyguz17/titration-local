# The Assistant on tasks

Slug: `tasks-assistant` · Created: 2026-11-12 · Branch: `feat/tasks-assistant` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-assistant`

## Request

`/analyze tasks-assistant`: the feature brief `docs/modules/07-tasks/tasks-assistant/brief.md` (the Assistant on tasks: the catalog, proposals of several tasks, Do it with the assistant).

## Understanding

A person asks the Assistant about their tasks and gets the answer from the real ones, with the tasks it used listed under the answer as links. They paste meeting notes and the Assistant answers with one confirmation card holding the tasks it wants to create; they accept, reject or ask for changes, and nothing exists before Accept. The Assistant adds a note when asked, fixes wording directly and confirms changes of substance. Three entries lead to it: Ask to add under the list, "Do it with the assistant" on a task (the task travels as context) and ⌘Enter from the Ask bar's task row. The Assistant never marks a task in progress or done.

## Scope

In:
- Five tools on tasks for the Assistant: list, get, create, update, add a note. No tool changes a status.
- Creating and changing tasks after one confirmation, on the existing confirmation card of a Plan, which now takes its icon, title, rows and Accept label from what the Assistant sends.
- A note and an explicit wording fix happen without a card; the Assistant decides by judgement, guided by its instructions.
- Sources that name things of the app: the tasks used, each opening its task.
- A task created by the Assistant says "From the Assistant" and opens the Conversation it came from; notes and edits made through the Assistant carry its mark in Activity.
- Ask to add, "Do it with the assistant", ⌘Enter on the Ask bar's task row; all three disabled with the existing notice when the Assistant is unavailable.

Out:
- `propose_tasks` and `propose_task_edit` as tools, and a proposal card of its own: replaced by the confirmation of a Plan (decision 3).
- "N tasks waiting in the conversation" on the Tasks page: nothing shows outside the Conversation while the Assistant waits (decision 4).
- Assigning to someone else: one person until Identity, pending row 193 (decision 1).
- The tools of the thing a task is about (Report's sections and blocks, hooks): their modules. The Assistant says it has no tool for it yet (decision 2).
- The viewer and roles, and a policy per tool in `/capabilities`: Admin, pending row 45. The tools appear in `/capabilities` like every MCP tool.
- Seeded tasks: none; validations create their own.
- A release.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | For and reassigning with one person | As in `tasks-page`: every task is for the person there is; "for <name>" is drawn and fixed; ids are stored so Identity is one foreign key later. Asked to give a task to someone else, the Assistant says assigning to others is not available yet. The date stays editable | Row 193; no second rule only the Assistant would have |
| 2 | "Do it with the assistant" when the thing has no tool | Everything is wired for real: the task travels as context and the Assistant works with the tools it has. With no tool for the thing it says so in words, nothing simulated; when that module's tools arrive it works with no change here | Honest, and other modules are built in parallel |
| 3 | How a proposal of tasks works | It is a Plan: the Assistant proposes, the person accepts, rejects or asks for changes, and only after Accept the Assistant creates the tasks. It keeps the look of T9: the one confirmation card is generic and takes icon (by kind), title, rows (text and a detail line) and the Accept label from what the Assistant sends | One standard way to accept; the card is reused by other modules |
| 4 | "N tasks waiting in the conversation" | Removed. Nothing happens or shows outside the Conversation while planning | The page has no reason to announce a pending confirmation |
| 5 | A note: direct or confirmed | Direct. The Assistant adds it and says so in one line | Quick things need no card |
| 6 | Changing an existing task | The Assistant's judgement, guided by instructions: an explicit wording fix on one task is applied directly; a change of substance (a date, what the task is about, several tasks, anything interpreted) is confirmed on the card, one row per task with the change under its line | Not every case can be listed |
| 7 | Sources under an answer about tasks | The sources line names things of the app in general (kind, name, link); here the tasks used, each opening its task. Run sources stay as they are | Shows where the answer came from; reusable by Report |
| 8 | "From" on a task the Assistant created | "From the Assistant" with a link that opens the Conversation; text only when that Conversation no longer exists. Activity's "created" carries the person, who approved | The way back to the notes |

## Contract

Names are the ones to use; shapes follow the existing style of each service.

- `POST /tasks` origin: besides `by-hand` and `ask-bar`, `{"kind": "assistant", "conversation": "<Conversation id>", "page": null}`. `conversation` is required for `assistant` and rejected (400) for the other kinds. The task answers with the same origin.
- `POST /tasks/{id}/notes` and `PUT /tasks/{id}`: optional `"via": "assistant"`. The Activity lines they write (`note`, `edited`) answer with `"via": "assistant"`; absent or null otherwise. The person stays the author.
- MCP tools (`services/mcp/Titration/TaskTools.cs`, tests in `Titration.Mcp.Tests/`): `titration_list_tasks(status?, q?)`, `titration_get_task(id)` (read only); `titration_create_task(line, details?, dueOn?, reference?, conversation)` (origin `assistant`); `titration_update_task(id, line?, details?, dueOn?, reference?)` and `titration_add_task_note(id, text)` (both `via: assistant`). No tool calls `PUT /tasks/{id}/status`.
- `confirm_plan` (services/assistant): optional `presentation: { kind: string, acceptLabel: string }` and an optional `detail` per step. The Plan's name is the card's title. Stored with the waiting turn and sent to the web with the confirmation. Absent: a Plan exactly as today. The limit on the number of steps applies only without a presentation.
- Sources (services/assistant → web): next to the run source, `item` sources `{ kind, id, name, href }`. For tasks: `kind: "task"`, `name` the line, `href` `/tasks?task=<id>`.
- Turn context (web → assistant): a task as the item `{ id, kind: "task", label: <line> }` plus its `details`, `status` and `reference` (`kind`, `label`, `href`) when present. The context the Assistant receives also names the Conversation id and the person.

Card copy the instructions give the Assistant: kind `tasks`; title "N tasks from <where>" ("1 task from …"); row text the line; row detail "for <person> · by <weekday or date>", or "for <person>" with no date; Accept label "Accept N tasks" / "Accept 1 task". For changes: row detail the change ("by Friday, was Wednesday"; "line was: <old line>"); "Accept change" / "Accept N changes".

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | Origin `assistant`, `via` on notes and edits, a migration | `.agents/skills/backend/SKILL.md`, `Titration.Application/Tasks/`, `Titration.Api/Tasks/TasksEndpoints.cs`, `Titration.Infrastructure/Database/Migrations/030_tasks.sql`, `Titration.Tests/Tasks/` |
| `services/mcp` | The five task tools | `services/mcp/README.md`, `services/mcp/Titration/*Tools.cs`, `Titration/TitrationClient.cs`, `Titration.Mcp.Tests/` |
| `services/assistant` | Instructions and tool lists, the presentation on `confirm_plan`, item sources, the task in the turn context | `services/assistant/README.md`, `.agent/agents/*.md`, `src/conversation/tools/` (README, `confirm-plan.ts`), `src/conversation/confirmation.ts`, `tool-source.ts`, `turn-context.request.ts`, `infrastructure/system-prompt.ts` |
| `packages/ui` | The confirmation card takes icon, title, rows and label | `.agents/skills/ui/SKILL.md`, `src/components/proposal/` (story `Tasks`) |
| `apps/web` | The card, source links, From, the Assistant's mark in Activity, the three entries | `apps/web/src/shell/AssistantConfirmation.tsx`, `AssistantAnswerView.tsx`, `Palette.tsx`, `currentPage.ts`, `stores/assistant.ts`, `pages/tasks/` |
| `docs/`, `ROADMAP.md` | Decision log of the Tasks brief, the roadmap lines | `docs/design/modules/07-tasks/brief.md`, `ROADMAP.md` |

Design: `docs/design/mockups/tasks/Assistant-Tasks.dc.html` (T9, the card; not the page sentence), `Main.dc.html` (T1), `Ask-Bar-Task.dc.html` (T8). Decisions: ADR 0005, 0010, 0015, 0018, 0020.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-read-and-note` | The Assistant answers from the real tasks, adds a note with its mark, refuses to change a status | 5 |
| `02-item-sources` | The tasks used show under the answer and open the task | 2 |
| `03-confirmation-card` | The generic confirmation card creates and changes tasks; "From the Assistant" opens the Conversation | 3 |
| `04-entry-points` | Ask to add, Do it with the assistant, ⌘Enter from the Ask bar; the docs | 4 |

## Design gaps recorded

Rows 195 (T9 and T1 still draw the waiting sentence and a card of its own) and 196 (the confirmation card for a change to existing tasks is not drawn) in `docs/design/05-pending.md`, committed on `feat/tasks-assistant` (42b61e03).

## Open questions

None. The briefing does not end with open questions.
