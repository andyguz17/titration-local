# Ticket 03 · The Assistant in a published playbook

Feature: `playbook-versions-and-fixes` · Epic: `05-playbook-versions` · Size: L · Depends on: `05-playbook-versions/02-publish-again-and-choose`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 20) and `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (decision 6; "What was found", the Assistant)
- `../01-versions-stored/spec.md` and `../02-publish-again-and-choose/spec.md`: the fields, routes and codes used here, exactly as written there
- Board A4: `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/proposal/project/Publish-Asking.dc.html` and its folded board in `docs/design/mockups/conversation-first/project/` (what the person sees; the Assistant's sentences on it are an example, not copy)
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`, `0038-playbooks-as-files-in-titration.md` (point 8)
- `services/assistant/src/conversation/infrastructure/playbook-draft-reader.ts` (keeps only `status === 'draft'`) and its spec, `system-prompt.ts` (`draftLine`, `TurnContextFacts`) and `system-prompt.spec.ts`, `installed-playbooks.ts`
- `services/assistant/.agent/skills/product/playbook-studio/SKILL.md`, `skills/product/tool-choice/SKILL.md` (the playbook line), `agents/assistant.md` (the `tools:` list), `src/conversation/infrastructure/agent-knowledge-files.spec.ts`
- `services/mcp/Titration/PlaybookDraftTools.cs`, `PlaybookTools.cs`, `TitrationClient.cs`, `services/mcp/README.md` (the playbook-draft paragraph and the tools table), `services/mcp/Titration.Mcp.Tests/PlaybookDraftToolTests.cs`, `PlaybookDraftAboutToolTests.cs`

## Requirement

In the conversation of a published playbook the Assistant knows what it is working on, its draft tools work, and it can publish. Tools and facts only: nothing here says how the Assistant should behave in a given situation; when it reads, changes or publishes is its judgement.

**Turn context (assistant).** `PlaybookDraftReader` keeps a published draft too and reads from `GET /conversations/{id}/playbook-draft` the fields of ticket 01: `playbookId`, `version`, `installedVersion`, `nextVersion`, `unpublishedChanges`, `whatChanged`. A draft never published keeps today's line unchanged ("This Conversation is making a playbook: …"). A published one gets one line that starts `This Conversation holds a published playbook:` and gives, as data: the draft id, the playbook id, the name, the version people get, the installed version (or that none is installed), whether changes are not published and then the next version number, the pieces (kind, name, id, whether each runs), the Guide's state and the open questions, as the draft line gives them. Every value goes through `literal`, as today. An unusable answer still means no line and one `assistant.playbook_draft` warning.

**Tools (mcp)**, thin calls to titration in `PlaybookDraftTools`, with the identity headers of the turn:

| Tool | Arguments | Calls | Result `data` |
|---|---|---|---|
| `titration_publish_playbook` | `draftId`, optional `version` | without `version`: `POST /playbook-drafts/{id}/publish`; with it: `POST /playbook-drafts/{id}/versions/{version}/publish` | `{ published: true, playbookId, version, previousVersion, installed, missing? }` and the link to the conversation's studio the other draft tools give |
| `titration_write_playbook_what_changed` | `draftId`, `text` (one line, at most 120 characters) | `PUT /playbook-drafts/{id}/what-changed` | `{ written: true, whatChanged }` |

A refusal that says where the playbook stands is a result, not a tool error: `{ published: false, reason }` for `draft_not_found`, `nothing_to_publish`, `no_analysis`, `no_guide`, `no_purpose`, `no_questions`, `open_questions`, `piece_does_not_run`, `name_taken`, `version_not_found`, `version_already_published`, `requirements_not_met`, `requirements_unchecked` and `playbook_files_invalid`; `{ written: false, reason }` for `draft_not_found` and `not_published`. Anything else is a tool error with the service's sentence. `titration_publish_playbook` is not read-only; its description says it does what the Publish button does, that it also installs for the Organization, and that with `version` it makes a stored version the one people get again without changing the draft.

`titration_get_playbook_draft` also answers `versions`: the body of `GET /playbook-drafts/{id}/versions` (`items` and `publications`), empty for a draft never published; the draft fields of ticket 01 pass through as they come.

The tools that said "a draft that is published cannot be written/changed" lose that sentence and the `draft_published` result: `titration_write_playbook_guide`, `titration_answer_guide_question`, `titration_write_playbook_notes`, `titration_write_playbook_about`, `titration_add_playbook_piece`, `titration_remove_playbook_piece`. `titration_discard_playbook_draft` keeps `draft_published`: a published playbook is not discarded.

**Knowledge (assistant).** `agents/assistant.md` carries the two new tools. The skill `playbook-studio` is rewritten where it is no longer true, in its own style (short facts):

- "Use when" also names the published line.
- Know: after Publish the conversation stays the studio; a playbook has versions `1.0.0`, `1.1.0`, …; a change makes the next version, which nobody gets until it is published; one version is published at a time; publishing installs it for the Organization in the same step; an earlier version can be published again and the newer one stays; analyses saved from an earlier version stay as they are; what the published line of the turn context gives.
- Tools: the two new ones with their results and refusals; `versions` in `titration_get_playbook_draft`; the "what changed" line is one short line per version, shown in the version list, and a line worked out from the changed pieces is used when none was written; an analysis or a report made in this conversation is a piece from the start, published or not.
- Removed: "There is no tool to start a playbook and none to publish one" becomes "There is no tool to start a playbook"; "When asked to publish, say that the person presses Publish"; every `draft_published` result except the discard's.
- Avoid and Check keep "saying a playbook was published or installed when no tool result says so".

`tool-choice/SKILL.md` names the two tools on its playbook line. `services/mcp/README.md` gets both tools in the table and in the paragraph, the `versions` of the read, and loses the `draft_published` results that are gone.

## Acceptance

1. `tools/list` of the MCP server holds `titration_publish_playbook` and `titration_write_playbook_what_changed`.
2. On a published draft with a change, `titration_write_playbook_what_changed` answers `written` true and `GET /playbook-drafts/{id}` shows the line; on a draft never published it answers `written` false, `not_published`.
3. `titration_publish_playbook` with only `draftId` answers `published` true with the next version and `GET /playbooks/installed` answers it; called again it answers `published` false, `nothing_to_publish`; on a draft with an open question, `open_questions`.
4. With `version` `1.0.0` it answers `published` true, `version` `1.0.0`, and the draft's `newestVersion` is unchanged; with `9.9.9`, `version_not_found`.
5. `titration_write_playbook_notes`, `titration_write_playbook_about` and `titration_add_playbook_piece` on a published draft answer their success result.
6. `titration_get_playbook_draft` of a published draft answers `versions.items` newest first.
7. In the conversation of a published playbook, the turn context of the next turn has the published line with the versions titration answers (unit test on `buildTurnContext`/`draftLine` and on the reader).
8. In that conversation, asking the Assistant to change the analysis ends with `unpublishedChanges` true, and an analysis it makes there is a piece of the playbook; asking it to publish ends with the draft at the next version, installed.

## Constraints

- The system prompt stays identical on every turn (ADR 0020): the facts travel in the turn context line and the skill, never in the prompt.
- The skill and the descriptions state facts, tools, results and refusals. No "when the person says X, do Y", no wording for the Assistant's replies.
- Rule 20: `playbook-draft-reader.spec.ts` "has no draft, and no warning, once the draft is published", the system-prompt test "says nothing of the studio once the draft is published" and the MCP tests that expect `draft_published` from a write are rewritten or deleted here; say which in the report. New tests, by these exact names: assistant `names the published playbook and its versions in the turn context`; mcp `Publish_answers_the_version_and_a_refusal_is_a_result`.
- `agent-knowledge-files.spec.ts` stays green: every tool a skill names is in the agent's list and exists.
- Rule 12: the reader's warning keeps ids and a cause only; a tool logs the draft id, the version and the outcome, never a name or a text.
- Follow the existing structure of the workspaces; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change in titration (tickets 01 and 02 made the routes) or in the web.
- A tool to start, discard differently or delete a playbook; "Update available".
- Scripting what the Assistant says after a publish.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass or were changed under rule 20.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test`, `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched and the tests changed or deleted.
