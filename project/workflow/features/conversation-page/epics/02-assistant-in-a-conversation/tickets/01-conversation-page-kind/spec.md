# Ticket 01 · The conversation as a page kind

Feature: `conversation-page` · Epic: `02-assistant-in-a-conversation` · Size: M · Depends on: none

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` (the decisions; the row "Context" of "Settled by logic" is this ticket)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/02-assistant-in-a-conversation/epic.md`, "Notes for the tickets"
- `AGENTS.md` (rules 1, 2, 3, 4, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0018-assistant-contract.md` (the page kinds; the form of its dated "## Amendment" sections) and `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (page guides, the Shell's client tools)
- `services/assistant/README.md` (the paragraphs on `POST /conversations/{id}/turns`, "Turn log" and `GET /catalog`)
- `services/assistant/src/conversation/catalog-command.ts` (`PAGE_KINDS`), `turn-context.request.ts`, `get-catalog/get-catalog.request.ts`, `commands/home-commands.ts`, `commands/command-run.ts`
- `services/assistant/migrations/0015_attention_row_starters.sql`, `0016_home_commands.sql`, `0017_command_position.sql` (the rows seeded for `home`)
- `services/assistant/.agent/skills/pages/page-home/SKILL.md`, `services/assistant/.agent/README.md`, `services/assistant/.agent/agents/assistant.md` and `page-explainer.md` (their `skills:` lists), `services/assistant/src/conversation/infrastructure/skill-library.ts` (`pageGuideOf`: the guide of a kind is `page-<kind>`)
- `services/assistant/test/catalog.e2e-spec.ts`, `test/conversation.e2e-spec.ts` and every spec under `services/assistant/src` that names `home` (find them with a search before editing)
- `apps/web/src/services/assistant/assistant.contract.ts` (`PageKind`), `apps/web/src/shell/pageKind.ts`

## Requirement

The Assistant service knows the conversation as a place of its own. The page kind `conversation` replaces `home` everywhere in the contract:

- A turn, a resume and a Continue accept `context.page.kind` `conversation` and no longer accept `home`.
- `GET /catalog?page=conversation` serves the commands that were Home's (`attention`, `fresh`, `re-run`, `open`, and the three tied to the selection `attention-row`: `what-is-this`, `why-needs-me`, `what-can-i-do`) with the name, label, description, policy, roles, starter, selections and position they have today, beside the commands offered on every page. `GET /catalog?page=home` is no longer a valid request.
- Those commands still run when a turn names them from a conversation. What the service tells the Assistant when one runs says what the person asks for and no longer names a Home page.
- The page guide `page-home` becomes `page-conversation`, the guide the orchestrator follows on the kind `conversation` and `page-explainer` carries. It describes the conversation page as the brief does: the person asks in a thread with a composer; no attention list, recent items or scheduled runs are on screen; what needs the person and how fresh the data is are read with `titration_list_attention` and `titration_describe_sources`; `navigate` opens pages. It keeps the facts about tools that are still true (re-running a failed scheduled run goes through a Plan) and drops every description of the Home screen. It states what exists; it does not dictate how an answer is worded.
- No file the Assistant reads (`services/assistant/.agent/`) names Home as a page the person is on.
- The `assistant.turn` log line keeps `pageKind`, now with the value `conversation`.
- The web keeps building: its `PageKind` type has `conversation` in place of `home`, and its fallback kind for a route that is not a menu entry is `conversation`, so the dock keeps working until epic 05 removes it.
- ADR 0018 gains a dated "## Amendment" section for the page kind `conversation`; `services/assistant/README.md` and `services/assistant/.agent/README.md` say the same.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `POST /conversations` with `{"origin":{"path":"/","label":"Conversation"}}` answers 201 with an `id`.
2. A turn sent to that conversation with `context.page` `{"path":"/conversations/<id>","label":"Conversation","kind":"conversation"}` streams: the first event is `turn`, no `error` event is sent, and the stream ends with `done` or `paused`.
3. `GET /conversations/<id>` then shows that turn with `context.page.kind` equal to `conversation`.
4. The same turn with `kind` `"home"` answers 400 with `code` `invalid_body`; the message lists `conversation` among the kinds and does not list `home`.
5. `GET /catalog?page=home` answers 400 with `code` `invalid_query`; its message lists `conversation` and not `home`.
6. `GET /catalog?page=conversation` with the role `editor` lists `attention` and `fresh` (policy `answers`), `re-run` (`proposes`), `open` (`does`) and `explain`; with the role `viewer`, `re-run` is absent.
7. `GET /catalog?page=conversation&selection=attention-row` lists `what-is-this`, `why-needs-me` and `what-can-i-do`, in that order among the `answers` commands.
8. `GET /catalog?page=analysis-editor` lists none of `attention`, `fresh`, `re-run`, `open`.
9. A turn that names the command `fresh` from a conversation is accepted: the stream sends `command` with `{"name":"fresh","policy":"answers"}` right after `turn`.
10. `GET /capabilities` lists a skill whose `id` or `name` is `page-conversation` and none that is `page-home`.
11. The `assistant.turn` log line of a turn asked from a conversation has `pageKind` `conversation` (a test of the service shows it).
12. `pnpm --filter @titration/web check` is green.

## Constraints

- `AGENTS.md` rule 9: Assistant, Conversation, Plan, Organization, source (never feed); never "chat".
- `AGENTS.md` rule 11: the kind is validated at the edge of the request, as today; no handler learns a second rule.
- `AGENTS.md` rule 12: logs keep ids and `pageKind`; never the question, the answer or a body field.
- `AGENTS.md` rule 20: tests that pinned `home` are changed to the new rule, not kept alive beside it.
- The contract change and every consumer go in the same change: the service, its unit and e2e tests, the web's `PageKind` and `pageKind.ts` (and the web tests that pin `home` as a kind), ADR 0018, both READMEs.
- The migration is a new file with the next free number after the highest in `services/assistant/migrations/` when the ticket is implemented (other tickets of this epic add migrations too). It rewrites `pages` of the product-default rows seeded by `0015` and `0016` from `home` to `conversation`. An applied migration is never edited.
- Nothing is migrated or seeded for stored Conversations or turns: everything stored is wiped on deploy.
- ADR 0018 is amended in place with a dated section; no copy of the document.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The four starters of Start and `title` / `subtitle` in the catalog: `02-assistant-in-a-conversation/02-start-starters`.
- Suggestions: `02-assistant-in-a-conversation/03-suggestions-in-a-turn`.
- How links are written and the rule about what the data cannot answer in `assistant.md`: `02-assistant-in-a-conversation/04-prompt-links-and-limits`.
- Routes, the Start entry and the mapping of `/` and `/conversations/:id` to the kind in the web: `03-start-and-conversation-page/01-routes-and-new-conversation`. Here the web changes only its `PageKind` type and its fallback kind.
- Removing the Home page, `GET /home/recent` and `GET /home/upcoming`: epic `05-retire-dock-ask-palette-home`.
- Removing the commands tied to `attention-row`: they move with the others; nothing is deleted here.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` and `pnpm --filter @titration/assistant test:e2e` are green; `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
