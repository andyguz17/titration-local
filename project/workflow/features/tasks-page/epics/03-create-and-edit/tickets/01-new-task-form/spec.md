# Ticket 01 · New task by hand

Feature: `tasks-page` · Epic: `03-create-and-edit` · Size: M · Depends on: `02-tasks-page/04-task-detail`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- The artboards `New-Task`, `New-Task-Invalid`, `New-Task-About` in `docs/design/mockups/tasks/`; `docs/design/modules/07-tasks/brief.md` (Decision log 2026-11-11)
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md` (decisions 2, 3, 7; "Contract")
- The model of a New form as the detail: `apps/web/src/pages/transforms/NewTransform.tsx`; a native date field: `apps/web/src/pages/analyses/AnalysisParameters.tsx`
- `apps/web/src/shell/currentPage.ts`, `apps/web/src/shell/entries.ts`, `apps/web/src/shell/href.ts`; the typeahead part from `02-tasks-page/01-ui-parts`

## Requirement

`/tasks/new` shows the form as the detail, the list staying on the left:

- The label "New task" and the title "What needs doing?".
- What to do: one line, the hint "One line with a verb."; required, at most 200 characters.
- Details (optional): a text area.
- For: a disabled field showing the session person's name.
- By when (optional): the browser's date field.
- About (optional): the typeahead. Closed, it shows "Nothing in particular" (the default) or the chosen thing as "<Kind> · <name>" with an × that goes back to "Nothing in particular". Focused and empty, the popup shows the group "The page you came from" with one row when the person reached Tasks from another page in this session (the thing that was open there, or the page itself, as the shell's current page reported it), and the hint row "Type to search analyses, transforms, sources and pages"; the placeholder is "Search analyses, transforms, sources and pages". While typing, the popup lists only matches, grouped Analyses, Transforms, Sources (from `SearchTaskReferences`) and Pages (the shell's menu entries whose name contains the text), the typed part marked; no match: one muted row "Nothing matches". Choosing a row closes the field on it. The reference sent is `{ kind, label, href, id, version: null }`, the link built by the web for that thing (`kind` `page` for a page).
- Create sends `CreateTask` with origin `by-hand`; on success the task is in the list and open at `/tasks?task=<id>`, the counts updated without a reload. With the line empty, Create marks the field and shows "Write what to do." under it and sends nothing. A failed request keeps the form as typed and shows the failure the way `NewTransform` does.
- Cancel returns to `/tasks` and creates nothing.

The form accepts a starting line and a starting About through the address, so the Ask bar can open it filled in (`05-ask-bar/02`).

## Acceptance

1. `/tasks/new` shows the five fields; For shows "Maya Okafor" and cannot be edited; About shows "Nothing in particular"; no list of things is visible.
2. Create with an empty line shows "Write what to do." and creates no task; typing a line removes the message.
3. Create with a line and nothing else opens the new task: From "Created by hand", By when "No date", About "Not about anything in the app"; it is the first row of Open and the counts grew by one.
4. After visiting Reports and then Tasks, focusing About shows "The page you came from" with Reports and the hint row; opening `/tasks/new` directly shows only the hint row.
5. Typing part of an existing analysis's name lists it under Analyses with the typed part marked and nothing that does not match; choosing it shows "Analysis · <name>" with ×; × restores "Nothing in particular".
6. A task created about that analysis shows it in About, and Open leads to that analysis.
7. A date chosen in By when shows on the created task.
8. Cancel leads to `/tasks` and the counts are unchanged.

## Constraints

- No modal; the popup of the typeahead is the only floating surface. No cap on matches.
- For is never a picker. No people list.
- Library parts only; plain string search parameters.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Editing an existing task and Point it at something (ticket 02).
- CDS hooks and reports as search results; a date picker of our own.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
