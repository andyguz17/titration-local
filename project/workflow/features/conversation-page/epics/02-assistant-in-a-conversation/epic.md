# Epic 02 · The Assistant in a conversation

Feature: `conversation-page` · Status: see `state.json`

## Goal

The Assistant service knows the conversation as a place of its own: a turn can be sent from it, its catalog serves the four starters of Start and the commands that were Home's, a finished turn carries up to three suggestions of what to ask next, and the Assistant knows how to link what it names and is free to say in text that the data cannot answer.

## Why this is one testable unit

Everything is observable with requests to the Assistant service on its port: the catalog, a turn's stream and the stored conversation. No page is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversation-page up
```

Open: the Assistant at http://localhost:3300. Ready when: `GET http://localhost:3300/health` answers 200.

Every request carries the headers `X-Organization-Id`, `X-User-Id` and `X-User-Role` as `services/assistant/README.md` describes.

## Scenarios

### S1 · The conversation is a place

- Given: the stack up
- When: the person sends `POST http://localhost:3300/conversations` with `{"origin":{"path":"/","label":"Conversation"}}` and then a turn to it with `context.page` `{"path":"/conversations/<id>","label":"Conversation","kind":"conversation"}` and the text "How many patients do we have?"
- Then: the create answers 201; the turn streams events and ends with `done`; the same turn with `kind` `"home"` answers 400 `invalid_body`

### S2 · The four starters

- Given: the stack up
- When: the person sends `GET http://localhost:3300/catalog?page=conversation`
- Then: `starters` has exactly four entries, in this order, each with `command`, `title`, `subtitle` and `text`: "Analyse something" / "Get the numbers behind a question" / "I want to analyse something"; "Write a report" / "Turn results into a document to share" / "I want to write a report"; "Follow up on a finding" / "Give someone a task and track it" / "I want to follow up on a finding"; "See our data" / "What we receive and how fresh it is" / "What data do we receive and how fresh is it?". `commands` lists the commands that were Home's. `GET /catalog?page=home` answers 400

### S3 · Suggestions come with the answer

- Given: a conversation
- When: the person sends the turn "How many patients do we have?" and reads the stream, then `GET /conversations/<id>`
- Then: the stream carries at most one `suggestions` event before `done`, with between zero and three short texts; the stored turn has the same `suggestions`; no suggestion is longer than 80 characters

### S4 · It says what is missing and links what it names

- Given: a conversation
- When: the person asks "Which collectors have the most contaminated blood cultures?"
- Then: the turn ends with `done` and outcome `answered` (not `paused` with reason `question`), and its text contains at least one Markdown link whose address starts with `/`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-conversation-page-kind` | M | none | Page kind `conversation` replaces `home` in the contract: turn context, origin, page guide, catalog rows that were Home's, logs; ADR 0018 amendment |
| `02-start-starters` | M | `01-conversation-page-kind` | Four commands for Start with title, subtitle, sentence and instructions, seeded by migration; a catalog starter carries `title` and `subtitle` |
| `03-suggestions-in-a-turn` | M | `01-conversation-page-kind` | A local tool the Assistant calls when it closes an answer; a `suggestions` stream event; `suggestions` stored on the turn; ADR 0018 amendment |
| `04-prompt-links-and-limits` | S | `01-conversation-page-kind` | The prompt says how to write links to things of the product; the rule that forces `ask_person` with "Stop here" when the data cannot answer is removed |

## Notes for the tickets

- The contract is hand-written: ADR 0018 (`docs/decisions/0018-assistant-contract.md`) is amended in place with a dated "## Amendment" section, and `services/assistant/README.md` is updated. The web client (`apps/web/src/services/assistant/assistant.contract.ts`) is changed by epic 03 and 04 tickets; within this epic the service changes and the web's `PageKind` type gains `conversation` only as far as the build needs (ticket 01 keeps `pnpm --filter @titration/web check` green).
- `01-conversation-page-kind`: `PAGE_KINDS` in `services/assistant/src/conversation/catalog-command.ts` loses `home` and gains `conversation`. A new migration (after `0021`) rewrites `pages` of the catalog rows seeded for `home` (migrations `0015`, `0016`) to `conversation`. The page guide `services/assistant/.agent/skills/pages/page-home/` becomes `page-conversation` and describes the conversation page (no attention list on screen; the person asks; `navigate` opens pages). Nothing is seeded or migrated for old stored conversations: stored data is wiped on deploy. The web sends `conversation` from Start and from a conversation once epic 03 lands; until epic 05 removes the dock, the web's fallback kind for an unmatched route moves from `home` to `conversation` so the dock keeps working in between.
- `02-start-starters`: command names `start-analyse`, `start-report`, `start-follow-up`, `start-data`; `pages` = `["conversation"]`; `position` keeps the order of the brief. The instruction of each command gives the Assistant context (what the person picked and that they have not said what about yet), not a script of its answer. `GET /catalog` returns `starters: [{command, title, subtitle, text}]`; a command with no title is not a starter tile. The commands that were Home's keep their `starter` text but have no title, so they do not show as tiles.
- `03-suggestions-in-a-turn`: tool name `suggest_next`, at most three texts, each at most 80 characters, validated at the edge of the tool (extra ones are dropped, not an error). Follow the pattern of `services/assistant/src/conversation/tools/` and `infrastructure/client-tools.ts`: the result becomes the `suggestions` event and the `turns.suggestions` column (new migration). The Assistant decides whether to suggest; the prompt says the tool exists and what it is for. A turn that pauses (Plan, question, client tool) or is stopped carries no suggestions.
- `04-prompt-links-and-limits`: `services/assistant/.agent/agents/assistant.md`. Links are Markdown with addresses inside the product, built from what tools return (`ToolLink.Path`, `steps[].link`, item `href`): `/analyses/<id>`, `/reports/<id>`, `/tasks?task=<id>`, `/data/sources`, `/data/sources?source=<id>`, `/data/transforms?transform=<id>`. Never an invented address. Remove line ~99's rule (a request the data cannot serve is always asked with `ask_person` and "Stop here"); keep "If you do not know or cannot do something, say so plainly". Do not add a scripted cannot-answer template.
- Logs: `assistant.turn` keeps `pageKind`; add the count of suggestions, never their text.
- Validation: the stack of slot 3; requests with `curl`. Steps that depend on the model's wording check structure only (event names, counts, lengths, presence of a link), never exact sentences.
