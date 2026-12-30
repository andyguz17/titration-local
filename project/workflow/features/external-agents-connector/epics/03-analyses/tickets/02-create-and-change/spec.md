# Ticket 02 · Create, change, check and save an analysis

Feature: `external-agents-connector` · Epic: `03-analyses` · Size: L · Depends on: `01-door/02-behind-the-door`, `03-analyses/01-page-check`

## Read first

- `.agents/skills/backend/SKILL.md`
- `docs/modules/14-external-agents/connector-analyses/brief.md`: `create_analysis`, `change_analysis`, `check_work`, `save_analysis`, "What does not depend on reading", "States", scenarios S1 to S8
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` and `0053-one-door-for-external-agents.md`, points 5 and 6
- `services/connector/guides/analysis.md`, `guides/calculations.md`, `guides/page.md`: what the agent is told these tools do; the tools must behave exactly so
- `services/mcp/README.md` and the sources of `titration_create_page_analysis`, `titration_write_calculation`, `titration_delete_calculation`, `titration_run_calculation`, `titration_write_page`, `titration_get_page_analysis`, `titration_save_analysis_to_library`
- `services/titration/Titration.Domain/Analyses/Pages/PageAnalysisWrite.cs`: writes that carry the same turn id are one version
- `services/connector`: `CheckPage` (ticket `03-analyses/01-page-check`), `GuideLibrary`, the clients, an existing tool

## Requirement

Four tools of the door, as the brief defines their inputs, statuses and answers. The points below settle what the brief leaves open.

1. **Work.** A piece of work is one request of the person: `work` is an opaque id the connector gives in every answer of `create_analysis` and `change_analysis`. Behind it are a turn id (a UUID made by the connector) and the Conversation of the analysis; every write of that work carries them, so the work is one version. A call that carries `work` continues it; one without starts a new piece of work. Work is held in memory with what was written, its status and its count of failed corrections; it is forgotten 24 hours after its last call.
2. **The guide comes first.** Without `guideCode` equal to the current code of the guide `analysis`, nothing is written: the answer has a problem saying so and carries the guide's text and code in `data`, so the next call can go through.
3. **`create_analysis`**, in the order of the brief:
   - Validate everything first: title 1 to 120 characters, calculation names unique and `^[a-z][a-z0-9_]*$`, every name in `reads` is a calculation sent, `from` complete, a page present unless `from` brings one. A problem here writes nothing.
   - Create the Conversation (origin label = the key's agent) and the analysis in it. From a playbook, Titration copies it; from a saved analysis, the connector reads that analysis's page and calculations and writes them into the new one before what the call sends.
   - Write the calculations in dependency order, each with the work's `change` ("Made by <agent>" on creation) and the title. A refusal or a failed result stops the work as `to_correct`, with the problem of that calculation (its name as `where`, the line when given, the reason, and how to fix it: for a time limit, the rewrite the upstream suggests).
   - Run the ones with parameters with the values in `parameters` of the call (`{<calculation>: {<name>: value}}`); a calculation with parameters and no values given is a problem.
   - `CheckPage` with the page's source and the calculations' names, asking for the picture. Failed: `to_correct`, the page is not written. Passed: write the page and read the analysis back.
   - Answer `ready` with `analysis` (id, name, version), `results` per calculation (rows up to 50, `rowCount`, `dataAsOf`, `trust: "quotable"`), warnings as `notes`, the `link`, and the picture.
4. **Time.** One call answers within 200 seconds. When the work is not finished by then it goes on in the background and the answer is `running` with `work`; `check_work {work}` waits up to 200 seconds more and answers the same way. Unknown `work` (a restart, or forgotten) is a problem that says the work was interrupted and that reading the analysis with `open` shows what was written.
5. **`change_analysis`**: `{analysis, basedOn, change, title, guideCode, work?, calculations?, remove?, edits?, page?, parameters?}`. With no `work`: `basedOn` must be the latest version, else a problem that says which versions were made since and by what change. With `work`: the same piece of work, `basedOn` not checked. Order: write and remove calculations; build the next page (the current source with each edit applied; an `oldText` that is absent or appears more than once is a problem that says which, before anything is written); `CheckPage`; write the page. A change with calculations only still checks the current page against them. While a change is `to_correct` after its calculations were written, the answer's `summary` says that the analysis in Titration may show a part that does not work until the correction is sent.
6. **Three corrections.** After three `to_correct` answers of the same work, the next one adds `stop: true` and a `next` that says to tell the person which part does not work and why, and to send nothing more for this work.
7. **`not_checked`.** When `CheckPage` could not run, the page is written all the same and the answer is `not_checked` with the reason.
8. **`save_analysis`**: `{analysis}`. Answers saved, already saved, or the problem that it has no page yet.
9. **The picture** goes in the tool result as image blocks after the JSON text (at most 4 tiles), and `data.picture` says how many there are and whether the page is longer. Extend the door's answer type for this; the picture is never logged.
10. **Roles.** These tools change things: a `viewer` key gets a problem and nothing is called.
11. Each internal tool used is added to the used-tools contract. Every sentence is the door's own; upstream sentences pass through `outward`.

## Acceptance

All against fake upstreams and a fake `CheckPage`.

1. `create_analysis` with a wrong `guideCode` writes nothing and answers the guide with its code; the same call with that code goes through.
2. A passing creation answers `ready`, with the calls behind the door in this order: Conversation, analysis, calculations, check, page; every write carries the same turn id.
3. A failing check answers `to_correct` and the page write was never called. A following `change_analysis` with the same `work` and a fixed page answers `ready`, and its writes carry the same turn id.
4. A calculation refused upstream answers `to_correct` naming it, and neither the check nor the page write was called.
5. `change_analysis` with a stale `basedOn` and no `work` writes nothing and names the versions made since.
6. An edit whose `oldText` appears twice is a problem and nothing was written.
7. A creation whose upstream takes longer than the call's time answers `running`; `check_work` then answers `ready` once it ends, and no second analysis was created.
8. The fourth `to_correct` of one work carries `stop: true`.
9. A viewer's key gets a problem on each of the four tools.
10. No answer matches `/titration_|hfs_/`.

## Constraints

- Nothing outside `services/connector` changes. If one version per piece of work, or the check before the write, cannot be had without changing another service, report BLOCKED with the exact reason.
- Nothing is deleted from Titration by these tools except a calculation named in `remove`.
- Logs: one `connector.work` line per step with `work`, `analysisId`, the step and its outcome; never titles, code, rows or source.

## Out of scope

- Reports, tasks and schedules (epic 04). The view inside the agent (epic 05).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/connector check` and `pnpm --filter @titration/connector test` are green.
- Nothing committed; the report lists the files touched.
