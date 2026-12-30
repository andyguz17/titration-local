# Ticket 01 · Start, find and open

Feature: `external-agents-connector` · Epic: `02-reading` · Size: M · Depends on: `01-door/02-behind-the-door`

## Read first

- `.agents/skills/backend/SKILL.md`
- `docs/modules/14-external-agents/connector-analyses/brief.md`: `start`, `find` and `open`, "Answer of every tool", "States"
- `services/connector/README.md`, an existing tool (`guide`) and the clients of ticket `01-door/02-behind-the-door`
- `services/connector/knowledge/essentials.md` and `services/connector/guides/sources.md`, `guides/playbooks.md`: what the agent is told these tools answer
- `services/mcp/README.md`, the tools `titration_list_library`, `titration_get_page_analysis`, `titration_list_analysis_versions`, `titration_get_calculation_source`, `titration_run_calculation`, `titration_read_playbook`, `titration_read_playbook_page`, `titration_list_reference_pages`, `titration_describe_sources`
- How the Assistant service builds the same facts for its own agent: `services/assistant/src/conversation/infrastructure/installed-playbooks.ts`, `saved-analyses.ts`, `organization-clock.ts`

## Requirement

Three tools of the door, none of which changes anything.

1. **`start`** (no input). `data`:
   - `organization` (id and name when Titration gives one), `agent` (the key's), `now` (date, time and time zone of the Organization; UTC and a note when the zone is not known), `dataAsOf` and whether data was received at all
   - `playbooks`: installed ones, each `{id, name, version, whenToUse, questions, copyOf?}`; and `readyToInstall`, the same without version
   - `savedAnalyses`: the 20 changed last, each `{id, name, playbook?, version, lastChange, changedAt}`, and `savedCount`
   - `guides`: each subject with its description
   - `essentials`: the text of `services/connector/knowledge/essentials.md`, loaded once at start
   `next` says to call `guide` before the first piece of work. With no data received, `summary` says there is no data yet.
2. **`find`**: input `{words?: string, kind?: "analysis" | "playbook"}`. Answers the matching saved analyses and playbooks (installed, and ready to install marked as such), most relevant first, at most 25 of each, with a count of the rest. Matching is on the words of names, titles, summaries and "when to use", case and accents ignored; no words lists everything by date. Each item carries its `link`.
3. **`open`**: input `{kind: "analysis" | "playbook", id, version?: number, parts?: string[], analysis?: string}`.
   - An analysis: `{id, name, version, versions: [{number, change, madeAt}], saved, playbook?, page, calculations}`. `page` is the whole source for a short page, or an index of its parts and definitions for a long one, with the parts named in `parts` in full, exactly as in the source (so that a text can be used as the `oldText` of an edit). Each calculation: `{name, language, code, parameters, reads, views, fromPlaybook, results?}`; `results` (rows up to 50, `rowCount`, `dataAsOf`, `trust: "quotable"`) for a calculation with no parameters, read from the stored result and not recalculated unless none is stored. `version` reads an earlier version. `links` holds the addresses of the analysis, of each calculation and of the data.
   - A playbook: `{id, name, version, installed, guide, notes, analyses: [{name, title, summary}]}`, and with `analysis` the source of that analysis's page (in ranges when it is long, with what to ask for next).
   - Something that does not exist is a problem with what there is ("The analysis has versions 1 to 3"), never an MCP error.
4. Every sentence and field name is the door's own. The answer never carries an internal tool name, the id of a Conversation as such, or a path that is not a full link.
5. Each internal tool and route used is added to the used-tools contract.

## Acceptance

1. `start` answers the essentials text, the seven guide subjects, and lists as `savedAnalyses` exactly what the internal library lists (fake upstream in tests).
2. `find {words: "pending"}` answers only items whose name, title or summary holds the word, each with a full `https?://` link.
3. `open` of a long analysis answers an index, and with `parts: ["by-ward"]` the text of that part exactly as the fake upstream holds it.
4. `open` with a version the analysis does not have answers a problem naming the versions there are.
5. No answer of the three tools matches `/titration_|hfs_/`.

## Constraints

- Nothing outside `services/connector` changes. `guides/` and `knowledge/` are read, never written.
- Answers stay under 100,000 characters: cut lists and rows and say so in `summary`.

## Out of scope

- Reports and tasks (epic 04). Any write.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/connector check` and `pnpm --filter @titration/connector test` are green.
- Nothing committed; the report lists the files touched.
