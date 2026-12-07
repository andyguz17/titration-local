# Ticket 01 · Home reads real tasks and the sidebar counts them

Feature: `tasks-page` · Epic: `06-home-and-sidebar` · Size: M · Depends on: `01-tasks-service/02-list-tasks`, `02-tasks-page/02-web-service-and-store`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`
- The artboard `Home-Tasks` in `docs/design/mockups/tasks/`; `docs/modules/01-home/home-page/brief.md` (the shape, sort and kinds of the three sections); `docs/decisions/0015-openapi-contract-titration-web.md` (the service sends meaning, not colours)
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md` (decisions 2, 8, 10)
- Service: `services/titration/Titration.Api/Home/HomeEndpoints.cs`, `Titration.Application/Home/` (the three list handlers and their DTOs), `Titration.Infrastructure/Home/` (the sample and Npgsql readers; `SampleUpcomingReader` names Tasks), `Titration.Tests/Home/`, the Tasks feature folder
- Web: `apps/web/src/pages/home/` (`NeedsYou.tsx`, `PickUp.tsx`, `ComingUp.tsx`, `when.ts`), `apps/web/src/stores/home.ts`, `apps/web/src/shell/AppSidebar.tsx` and its test, `apps/web/src/shell/entries.ts`, `apps/web/src/stores/tasks`
- `ROADMAP.md` ("How this document is kept", the Tasks group), `docs/testing/MANUAL_TESTING_MATRIX.md` (row 9.11)

## Requirement

Service, in the existing Home handlers (a tasks reader beside the others; nothing sampled):

- Needs you: one item per task to do (open or in progress) of the caller: kind label "Task for you", the line as the title, a context made of what it is about ("<Kind> · <name>", or "Not about anything in the app") and its date ("by <weekday month day>", with ", tomorrow" when due tomorrow; "no date" without one), the action label "Open", and a target that opens `/tasks?task=<id>`. The item says whether it is due tomorrow as meaning, with the smallest addition to the item's contract that lets the web paint only the date part in the warning colour. Ordered with the other kinds as the Home brief sorts them; among tasks, due tomorrow first, then dated, then the rest newest first. Who asked is never part of the row.
- Pick up where you left off: when the caller has tasks to do, one item "N tasks for you" ("1 task for you" for one) with the detail "M due tomorrow" when M is above zero, the type label "Tasks", opening `/tasks`. Absent with nothing to do.
- Coming up: for each day from today on which the caller has to-do tasks due, one entry at that day: "1 task due: <line>" for one, "N tasks due" for several, with a link to Tasks. Past dates give no entry.
- Remove the sample upcoming reader's stand-in for tasks due, if it holds one, and its comment.

Web:

- Home renders those items with its existing parts; the date part of a task due tomorrow is in the warning colour. The Needs you count includes the task rows.
- The sidebar's Tasks entry shows the number of tasks to do in a badge, and nothing when it is zero. It is read at start and follows every create, status change and reopen done in this browser without a reload, on any page.
- Home shows current tasks when the person returns to it after changing a task in this browser, without a reload.

Documents:

- `ROADMAP.md`: move the Tasks page line as "How this document is kept" says for a feature being built, and update "Last updated". Leave the pull request reference for the committer.
- `docs/testing/MANUAL_TESTING_MATRIX.md`: make row 9.11 true for what Home shows now.

## Acceptance

1. With nothing to do, `GET /home/attention` has no "Task for you" item, `GET /home/recent` no "tasks for you" item, `GET /home/upcoming` no "task due" entry; Home shows none and the sidebar's Tasks entry has no number.
2. With two tasks to do, one due tomorrow about nothing and one undated about Reports: Needs you has two "Task for you" rows; the first is the one due tomorrow, its context ends with "tomorrow" in the warning colour and begins "Not about anything in the app"; the second says "Page · Reports" and "no date"; each has one Open button; neither names who asked.
3. Pick up where you left off begins with "2 tasks for you" and "1 due tomorrow"; with one task and none due tomorrow it says "1 task for you" alone.
4. Coming up shows "1 task due: <line>" at tomorrow's date; with two tasks due the same day it shows "2 tasks due".
5. Open on a "Task for you" row lands on `/tasks?task=<id>` with that task shown.
6. The sidebar shows 2; marking one task done on the Tasks page makes it 1 without a reload, and going back to Home shows one row and "1 task for you".
7. A task of another person (`X-User-Id: daniel`) and a done task appear nowhere on Home.
8. The OpenAPI document carries the addition to the attention item.

## Constraints

- One handler per query as today; the tasks reader is scoped to the Organization and the person. Logs carry ids and counts, never a task's line.
- The shell does not import a page; the count comes from a store or a service.
- Library parts only; the service sends meaning, the web chooses the colour.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Overdue wording, email, the other Home kinds.
- Who asked; Team.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (Home handler and endpoint tests, the sidebar test, the Home page tests).
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
