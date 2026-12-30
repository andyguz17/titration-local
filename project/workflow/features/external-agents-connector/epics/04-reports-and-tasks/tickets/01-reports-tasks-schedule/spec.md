# Ticket 01 · Reports, tasks, schedules and installing a playbook

Feature: `external-agents-connector` · Epic: `04-reports-and-tasks` · Size: M · Depends on: `03-analyses/02-create-and-change`

## Read first

- `.agents/skills/backend/SKILL.md`
- `docs/modules/14-external-agents/README.md`, feature 3
- `services/connector/guides/reports.md` and `guides/follow-up.md`: what the agent is told these tools do; the tools must behave exactly so
- `services/mcp/README.md` and the sources of the page-report tools, the task tools, the run tools and `titration_install_playbook`
- `services/connector`: the tools of epic 03 (work, roles, `outward`, the used-tools contract), `find` and `open`

## Requirement

1. **`create_report`** (changes): `{analysis, title?}`. A report is made in a turn of a Conversation: use a new piece of work in the Conversation of the analysis. Answers `{report: {id, title, version}, blocks, offers}` and the link; an analysis that is not saved, or has no parts, is a problem that says so.
2. **`change_report`** (changes unless `compare`): `{report, title?, blocks?, compare?: true, updateTo?: number}`. `title` renames; `blocks` writes the whole ordered list (a kept block by its `id`, a new one without, a place by its `id` alone); `compare` reads what the analysis's latest version would change and changes nothing; `updateTo` updates the report to that version. Upstream refusals (`unknown-reference`, `title-in-text`, `references-gone`, an analysis still calculating) are problems with how to fix them, in the guide's words.
3. **`open` and `find` take reports**: `kind: "report"` answers `{id, title, version, analysis: {id, name, version, latest}, blocks, offers, versions}`.
4. **`task`**: `{action: "list" | "get" | "create" | "note" | "reword", …}`; `list` reads only (answers the tasks with what is due tomorrow and what is to do), the others change. `create` takes `{line, date?, about?: {analysis, part?, quote?, field?}}` and uses the Conversation of that analysis, or a new one when there is none. No action changes a task's status.
5. **`schedule`**: `{analysis, action: "run_now" | "set" | "stop" | "list", weekday?, time?}`; `list` reads only. An unsaved analysis, a playbook's own analysis, a run already under way and no schedule to stop are problems in the guide's words.
6. **`install_playbook`** (changes): `{playbook, personSaidYes: true}`; without `personSaidYes: true` it is a problem that says to ask the person first. Answers installed, or the reason it could not be.
7. Because one MCP tool is listed as read-only or not as a whole, list `task`, `schedule` and `change_report` as tools that change, and apply the viewer rule per action: a viewer may `list`, `get` and `compare`.
8. `guide` accepts every subject there is (nine now): lift any fixed count.
9. Each internal tool used is added to the used-tools contract; sentences are the door's own; logs carry no titles, lines or text.

## Acceptance

Against fake upstreams.

1. `create_report` of an unsaved analysis answers a problem and creates nothing.
2. `change_report {compare: true}` calls no write behind the door, also with a viewer's key.
3. `change_report {blocks}` with an unknown reference answers a problem naming it.
4. `task {action: "create"}` with `about` sends the analysis, the part and the quote upstream; with a viewer's key it is a problem.
5. `schedule {action: "set", weekday: 1, time: "06:00"}` answers the next run; on an unsaved analysis, a problem.
6. `install_playbook` without `personSaidYes` calls nothing behind the door.
7. No answer matches `/titration_|hfs_/`.

## Constraints

- Nothing outside `services/connector` changes. `guides/` is read only.

## Out of scope

- Deleting anything. Writing or publishing a playbook. Changing a task's status.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/connector check` and `pnpm --filter @titration/connector test` are green.
- Nothing committed; the report lists the files touched.
