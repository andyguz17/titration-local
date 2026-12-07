# The Tasks page

Slug: `tasks-page` · Created: 2026-11-11 · Branch: `feat/tasks-page` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` · Slot: 2

## Request

`/analyze tasks-page`: plan the feature brief `docs/modules/07-tasks/tasks-page/brief.md` (the Tasks page, creating by hand or from the Ask bar, Done, Home as the inbox).

## Understanding

A person opens Work › Tasks and sees what they have to do, filtered by one Open · In progress · Done control, with a search above the list. They create a task by hand or by typing "task: …" in the Ask bar, point it at a thing of the app or at nothing, edit it, move it to In progress and Done, reopen it and add notes. Home lists their tasks and the sidebar carries the count. Tasks are real data stored by the product's service: nothing is seeded, the page starts empty. There is one person today (the session's); everything that needs other people is drawn disabled until Identity exists.

## Scope

In:
- Tasks stored by `services/titration` for the Organization: create, get, list (status, search, counts), set status, add note, update, search things to point at.
- Work › Tasks: head, Mine | Team (Team disabled with a hint), summary, search above the list, status filter with counts, rows, empty state, the task detail, loading and error.
- New task by hand, the one required field, About as a typeahead, Edit with the same form, Point it at something in place.
- In progress, Done with the green band (who and when), Reopen, notes, every change in Activity (oldest first).
- "task: …" in the Ask bar: Enter creates the task about what is open and opens it in Tasks; Tab opens the New task form filled in.
- Home reads real tasks (Needs you, Pick up where you left off, Coming up by day); the sidebar count (Open + In progress).

Out:
- Seeded or sample tasks: the owner's rule (2026-11-11), deployed data comes only from people using the product.
- Other people: assigning to someone else, a people list, Team, the Everyone filter, avatars, who asked, the viewer's view. They wait for Identity (pending rows added by the design fold). Drawn disabled, never built.
- The paragraph excerpt with marked words and the figure in About, Assign from a selection: `tasks-in-report`.
- A version recorded by Done: the task service never looks versions up in another module; the band shows a version only when the reference carries one, which no reference created by this feature does.
- The Assistant creating, editing or reading tasks, Ask to add, "Do it with the assistant", ⌘Enter: `tasks-assistant`. Drawn disabled. The update contract is ready for it.
- Deleting a task (pending row): a wrong task is closed with Done.
- Email, overdue, reference gone: `tasks-notifications`. A dedicated dark artboard (pending row).
- A date picker of our own: By when uses the browser's date field, as Analysis parameters do.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Seed the demo's eight tasks or start empty? | Start empty. No seeded data; validations create their data through the product and remove it from the to-do list; none of it reaches the pull request. | Owner's rule: a deploy fills only with real use. |
| 2 | Where do people come from? | One person: the session's. Every task is created by and for that person. The contract names the person (`assignedTo`, `createdBy`, the actor of each Activity line) by the id the request carries, so Identity later adds a people table and a foreign key on the same columns. No people list, no roles, no configuration of people. Whatever the mockups show of other people is drawn disabled. | No Identity yet; do not lie about users and do not build their infrastructure. |
| 3 | What can a task point at? | A generic reference: kind, label, link, and optionally an id and a version given by whoever creates the task. The Ask bar points at whatever is open. The About search lists by name what `services/titration` knows today: analyses, transforms, sources. | A task is a description plus a link to navigate; no hard coupling to modules. |
| 4 | Which version does Done remember? | None of its own. Done records who and when. The band shows a version only if the reference carries one. | Versions change on every edit; a task tied to one would break. |
| 5 | Can a task be corrected or deleted? | Edited by hand, yes (line, details, date, about) through one update action the Assistant will reuse; "Point it at something" works. Delete is deferred. | Real data needs fixing; deletion is not designed. |
| 6 | The undrawn states | Decided on the proposal canvas and folded into the Tasks canvas as version 5 (first commit of the branch): empty, search, loading, error, the invalid form, About as a typeahead, Edit, Point it at something, Done without a version, Reopened, the Ask bar row, Home rows. | AGENTS.md rule 10. |
| 7 | About: open list or typeahead? | A typeahead. Closed field showing the choice ("Nothing in particular" by default, × clears a chosen thing); suggestions only while typing, grouped by kind with the hit marked; focused and empty it suggests only "The page you came from" and the hint "Type to search analyses, transforms, sources and pages". The popup floats over what is below. No cap on matches. | The list will grow a lot. |
| 8 | Counts | "To do" is Open + In progress everywhere: the sidebar count, Mine, the summary, Home. | One meaning in every place. |
| 9 | Enter in the Ask bar | Creates the task and opens it in Tasks. | As the brief states; confirmed on the canvas. |
| 10 | Coming up | One entry per day: "1 task due: <line>" or "N tasks due", with the Tasks link. | It must not fill with rows. |

## Contract

Service base (direct, slot 2): `http://localhost:5362`. The web reaches it through `/api/titration`. Every request carries `X-Organization-Id`; the person is the one the service's caller context names: the id from `X-User-Id`, or the development default `maya` ("Maya Okafor") without the header. An id with no known name shows as the id.

Task:

```json
{
  "id": "…", "line": "Check the Q3 number", "details": null, "status": "open",
  "assignedTo": { "id": "maya", "name": "Maya Okafor" }, "createdBy": { "id": "maya", "name": "Maya Okafor" },
  "dueOn": "2026-11-12", "dueTomorrow": true,
  "origin": { "kind": "by-hand", "page": null },
  "reference": { "kind": "analysis", "label": "Tests Pending at Discharge", "href": "/analyses/…", "id": "…", "version": null },
  "done": null, "createdAt": "…",
  "activity": [ { "kind": "created", "by": { "id": "maya", "name": "Maya Okafor" }, "at": "…", "text": null } ]
}
```

- `status`: `open` | `in-progress` | `done`. `origin.kind`: `by-hand` | `ask-bar`; `origin.page` is the name of the page the Ask bar was opened on, or null. `reference` is null or the object above; `kind` is a free word (`analysis`, `transform`, `source`, `page` today), `href` an in-app path beginning with `/`, `id` and `version` optional. `done` is null or `{ "by": person, "at": instant }`. `dueTomorrow` is computed by the service on the Organization's clock.
- Activity kinds and their `text`: `created` (null), `note` (the note), `started` (null), `done` (null), `reopened` (null), `edited` (one of "changed the line", "changed the details", "changed the date", "pointed it at <label>", "pointed it at nothing", "moved it back to Open"). Oldest first.

| Action (operation id) | Request | Answers |
|---|---|---|
| `CreateTask` | `POST /tasks`, `Idempotency-Key` required as on the other creations, body `{ line, details, dueOn, origin, reference }` | 201 task · 400 `task-line-required` (blank) · 400 `task-line-too-long` (over 200 characters) · 400 `task-invalid` (bad date, origin or reference) |
| `GetTask` | `GET /tasks/{id}` | 200 task · 404 `task-not-found` (also for another Organization) |
| `ListTasks` | `GET /tasks?status=&q=` (`status` defaults to `open`) | 200 `{ items, counts: { open, inProgress, done }, toDo, dueTomorrow }`; items are tasks without `activity`, of the caller, of that status, matching `q` (line, reference label, origin page; case-insensitive); counts ignore `q`; order: dated first by date, then newest; Done by `done.at` newest first. No cap. |
| `SetTaskStatus` | `PUT /tasks/{id}/status` `{ status }` | 200 task. To `in-progress`: a `started` line. To `done`: `done` set, a `done` line. Out of `done`: `done` null, a `reopened` line. `in-progress` to `open`: an `edited` line "moved it back to Open". Same status: 200, nothing added. 400 `task-invalid` for an unknown status. |
| `AddTaskNote` | `POST /tasks/{id}/notes` `{ text }` | 201 task with a `note` line · 400 `task-note-required` (blank) |
| `UpdateTask` | `PUT /tasks/{id}` `{ line, details, dueOn, reference }` | 200 task; one `edited` line per field that changed, none when nothing changed; the same 400s as `CreateTask` |
| `SearchTaskReferences` | `GET /tasks/references?q=` | 200 `{ items: [ { kind, id, label } ] }`: analyses, then transforms, then sources of the Organization whose name contains `q` (case-insensitive), each group by name; blank `q` gives no items. The web builds the link of each. No cap. |

Web addresses: `/tasks` with plain string search parameters `status` (`open` | `in-progress` | `done`), `task` (the open task) and `view=edit`; `/tasks/new`.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | The tasks feature folder (seven handlers), migration 029, Home readers | `.agents/skills/backend/SKILL.md`, ADR 0005, 0011, 0014, 0015, `services/titration/README.md`, the Documents feature (`Titration.*/Documents/`) as the model, `Titration.Application/Home/`, `Titration.Infrastructure/Home/Sample*Reader.cs` |
| `packages/ui` | Parts the page needs and the library lacks; `screens/tasks-main.screen.tsx` to version 5 | `.agents/skills/ui/SKILL.md`, ADR 0012, `docs/design/mockups/tasks/` |
| `apps/web` | `pages/tasks/`, `services/tasks/`, `stores/tasks`, the palette, the sidebar count, Home rows | ADR 0013, `apps/web/src/pages/transforms/` (the model), `apps/web/src/shell/Palette.tsx`, `apps/web/src/stores/palette.ts`, `apps/web/src/shell/AppSidebar.tsx`, `apps/web/src/pages/home/` |
| `docs/`, `ROADMAP.md` | Roadmap line, manual testing matrix row 9.11 | `ROADMAP.md` "How this document is kept" |

Design: `docs/design/modules/07-tasks/brief.md` (Decision log 2026-11-11) and `docs/design/mockups/tasks/` version 5: `Main`, `Mine-Empty`, `Search`, `Loading`, `Error`, `New-Task`, `New-Task-Invalid`, `New-Task-About`, `Edit-Task`, `Point-At`, `Task-Done`, `Reopened`, `Ask-Bar-Task`, `Home-Tasks`. Feature brief: `docs/modules/07-tasks/tasks-page/brief.md`.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-tasks-service` | Tasks through the service's endpoints, surviving a restart | 5 |
| `02-tasks-page` | Work › Tasks: empty, list, search, filter, detail, loading, error | 5 |
| `03-create-and-edit` | New task, the typeahead, Edit, Point it at something | 2 |
| `04-status-and-notes` | In progress, Done band, Reopen, notes | 1 |
| `05-ask-bar` | "task: …" with Enter and with Tab | 2 |
| `06-home-and-sidebar` | Home shows real tasks; the sidebar count | 1 |

## Notes for /execute

- Every validation uses the one Organization of the web app (`northgate-health`) and compares counts with a baseline, so the validators of this feature run **one at a time, in ticket order**, never in parallel.
- Validation data is created through the product or `tasks.sh` (this folder) with a line prefix per ticket (`VAL0103 …`) and closed with Done in the teardown; tasks cannot be deleted.
- The web serves `@helios/ui` from `packages/ui/dist`: build it (`pnpm --filter @helios/ui build`) before `stack.py tasks-page up`.

## Design gaps recorded

Raised by the design fold (first commit of the branch, `46f961cc`), at the end of `docs/design/05-pending.md`: row 192 (deleting a task), row 193 (Team, Everyone, avatars, who asked and the viewer's view waiting for Identity), row 194 (the dark theme of the Tasks artboards). Rows 48 and 55 closed for Tasks; row 46 partly (empty Mine, reopened).

## Open questions

None. The briefing does not end with open questions.
