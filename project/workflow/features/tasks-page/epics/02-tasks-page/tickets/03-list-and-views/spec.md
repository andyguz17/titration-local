# Ticket 03 · The list: views, summary, search, filter, rows and the empty state

Feature: `tasks-page` · Epic: `02-tasks-page` · Size: M · Depends on: `02-tasks-page/01-ui-parts`, `02-tasks-page/02-web-service-and-store`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/07-tasks/brief.md` and the artboards `Main`, `Mine-Empty`, `Search` in `docs/design/mockups/tasks/`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md` (decisions 2, 8; "Contract"; web addresses)
- The model page: `apps/web/src/pages/transforms/TransformsLanding.tsx`, `parameters.ts`; the placeholder to replace: `apps/web/src/pages/tasks/TasksLanding.tsx`, `routes.tsx`
- `apps/web/src/shell/entries.ts`, `apps/web/src/shell/href.ts`

## Requirement

`/tasks` replaces the placeholder with the page of the `Main` artboard, left side and frame:

- Head: the title, the lede "What you have to do. A task is one line, with a date if it has one, and it can point to the thing in the app it is about.", Ask and New task (New task leads to `/tasks/new`; its form is ticket `03-create-and-edit/01`).
- Views line: Mine | Team with Mine selected and its to-do count; Team disabled with the hint "Team arrives when more people can sign in". On the right the summary "N to do for you" and, when any, "M due tomorrow" in the warning colour; with nothing to do, "Nothing to do for you".
- The search above the list, placeholder "Search tasks": while a text is typed the list keeps the matching tasks of the selected status (the service's `q`), marks the hit in the row and says "N of M match", M being the count of that status; × clears.
- The filter Open · In progress · Done with the count of each; the choice is the `status` search parameter (absent means Open), so a reload and the browser's back keep it.
- Rows: the icon of the kind of thing the task is about (a circle when about nothing), the kind and name of the thing in the label line ("General" when about nothing), the date as "by <weekday>" with " · tomorrow" and the warning form when due tomorrow (no date: nothing), the line, and the origin with its age ("Created by hand · yesterday", "From the Ask bar · 3 h"). Choosing a row sets the `task` search parameter and marks the row selected (the detail is ticket 04).
- Under the list: New task, Ask to add disabled, and the note "A task for you also shows on your Home until you mark it done."
- Empty: when the selected status has no task and nothing is typed, "Nothing for you right now" under the filter, New task and the disabled Ask to add stay. When no task is open on the right: "Tasks you create show up here." with a New task button.

## Acceptance

1. With no to-do task, `/tasks` shows Mine selected, Team disabled, "Nothing to do for you", Open 0, "Nothing for you right now", and on the right "Tasks you create show up here." with New task.
2. After two tasks are created for the person, one due tomorrow, a reload shows "2 to do for you · 1 due tomorrow", Mine 2, Open 2, and two rows; the dated one is first and its date says tomorrow in the warning form.
3. A row about a thing shows that thing's kind and name; a row about nothing shows "General".
4. Typing a word that one line contains keeps that row with the word marked and shows "1 of 2 match"; × restores both.
5. Choosing In progress or Done changes the rows and puts `status=in-progress` or `status=done` in the address; a reload keeps the choice; Open removes it.
6. Team cannot be chosen by pointer or keyboard and shows its hint on hover and on focus.
7. Ask to add is disabled; New task leads to `/tasks/new`.

## Constraints

- Library parts and store reads only; no restyling in the app, no hex colours.
- Plain string search parameters (ADR 0013). The shell owns routing and keys.
- Words: never "chat", "tenant"; "Task" only for people.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The detail, the form, status changes, loading and error states (later tickets).
- Team's content, the Everyone filter, avatars.
- The sidebar count (epic 06).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
