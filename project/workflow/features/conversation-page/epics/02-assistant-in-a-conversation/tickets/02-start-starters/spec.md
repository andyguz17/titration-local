# Ticket 02 · The four starters of Start

Feature: `conversation-page` · Epic: `02-assistant-in-a-conversation` · Size: M · Depends on: `02-assistant-in-a-conversation/01-conversation-page-kind`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` (decision 3 and the table "Starter sentences")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/02-assistant-in-a-conversation/epic.md`, scenario S2 and "Notes for the tickets"
- `AGENTS.md` (rules 1, 2, 3, 4, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0018-assistant-contract.md` (`GET /catalog`: commands, policy, starters) and `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `services/assistant/README.md` (the paragraph on `GET /catalog` and the table of product defaults)
- `services/assistant/src/conversation/catalog-command.ts` (`CatalogCommand`, the order by policy, position, name), `catalog-store.ts`, `infrastructure/postgres-catalog-store.ts`, `get-catalog/get-catalog.handler.ts` and `get-catalog.query.ts` (`CatalogDto`)
- `services/assistant/src/conversation/commands/command-run.ts` and `commands/home-commands.ts` (how a command gets its instruction; a command without one is refused with 404 `command_not_found`), `send-turn/send-turn.handler.ts` (where the command of a turn is resolved)
- `services/assistant/migrations/0005_commands.sql`, `0016_home_commands.sql`, `0017_command_position.sql` (how commands are seeded and ordered)
- `services/assistant/test/catalog.e2e-spec.ts`, `src/conversation/get-catalog/get-catalog.handler.spec.ts`, `src/conversation/commands/command-run.spec.ts`, `src/conversation/infrastructure/postgres-catalog-store.spec.ts`

## Requirement

Start offers four ways to begin, and each is a command of the catalog that the Assistant runs with context behind it (decision 3: a starter is a preprompt).

The product catalog (Organization `*`) gains four commands for the page kind `conversation`, in this order:

| Name | Title | Subtitle | Sentence sent (`starter`) | Position |
|---|---|---|---|---|
| `start-analyse` | Analyse something | Get the numbers behind a question | I want to analyse something | 1 |
| `start-report` | Write a report | Turn results into a document to share | I want to write a report | 2 |
| `start-follow-up` | Follow up on a finding | Give someone a task and track it | I want to follow up on a finding | 3 |
| `start-data` | See our data | What we receive and how fresh it is | What data do we receive and how fresh is it? | 4 |

`pages` is `["conversation"]` for the four. The brief fixes nothing else about the rows, so they take the neutral values: `label` is the title, `description` is the subtitle, `policy` is `answers` (one policy for the four keeps the order of the table), `roles` are `viewer` and `editor`. State these in the report.

A catalog command may carry a title and a subtitle. `GET /catalog` answers `starters` as `[{command, title, subtitle, text}]`: the commands offered to the caller that have a title, in the catalog's order, `text` being the sentence the starter sends. A command with no title is not a starter. The commands that were Home's and `explain` keep their `starter` text in their rows and have no title, so they stay in `commands` and are not in `starters`.

A turn that names one of the four commands from a conversation runs under it: the instruction the service adds gives the Assistant context only (which starter the person picked on Start, and that they have not yet said what it is about). It does not script the answer: no wording, no fixed question, no list of steps to follow. What the Assistant does with it is its judgement.

The amendment of ADR 0018 and `services/assistant/README.md` describe the starter shape and the four rows.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET /catalog?page=conversation` with the role `editor` answers `starters` with exactly four entries, in this order: `start-analyse`, `start-report`, `start-follow-up`, `start-data`.
2. Each entry has exactly the fields `command`, `title`, `subtitle` and `text`, with the values of the table above, character for character.
3. The same request with the role `viewer` answers the same four starters.
4. `commands` of that answer still lists `explain`, `attention`, `fresh` and `open`; none of them is in `starters`.
5. On any other page kind (for example `analysis-editor`) no entry of `starters` lacks a `title`, and none of the four commands is in `commands`.
6. A turn sent from a conversation with the text of a starter and `"command":{"name":"<its command>"}` is accepted for each of the four: the stream sends `turn`, then `command` with that name, no `error`, and ends with `done` or `paused`; the stored turn has `command.name` equal to the command and `question` equal to the sentence sent.
7. The same turn sent with a page kind other than `conversation` answers 403 `command_not_allowed` and stores no turn.

## Constraints

- `AGENTS.md` rule 9: the titles, subtitles and sentences are the brief's, unchanged; Assistant, Conversation, Plan, never "chat".
- `AGENTS.md` rule 11: the catalog rules stay in `catalog-command.ts` and the handler; the store only reads rows.
- `AGENTS.md` rule 12: the catalog read and the turn log keep ids, the command name and `pageKind`; never the sentence sent.
- `AGENTS.md` rule 20: tests that pinned starters without a title are changed to the new rule.
- The contract change and every consumer in the same change: the service, its unit and e2e tests, ADR 0018 (a dated "## Amendment" section, in place) and `services/assistant/README.md`. The web client is not changed here (see Out of scope): the added fields do not break its build; verify with `pnpm --filter @titration/web check`.
- The migration is a new file with the next free number after the highest in `services/assistant/migrations/` when the ticket is implemented (other tickets of this epic add migrations too). It adds what a row needs to carry a title and a subtitle and inserts the four rows. An applied migration is never edited.
- Nothing is migrated for old stored data: everything stored is wiped on deploy.
- The instruction of a command follows the existing place and form of `services/assistant/src/conversation/commands/`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The page kind `conversation` and moving Home's commands to it: `02-assistant-in-a-conversation/01-conversation-page-kind`.
- The starter tiles, Start and the web's reading of `title` and `subtitle` (`apps/web/src/services/assistant/assistant.contract.ts`): `01-ui-parts/02-start-composer-and-starters` and `03-start-and-conversation-page/03-start-page`.
- Playbooks and their questions: `conversation-playbook-questions`.
- How the Assistant answers a starter: not specified anywhere, on purpose.
- A per-Organization or per-role editor of starters (Admin).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` and `pnpm --filter @titration/assistant test:e2e` are green; `pnpm --filter @titration/web check` stays green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
