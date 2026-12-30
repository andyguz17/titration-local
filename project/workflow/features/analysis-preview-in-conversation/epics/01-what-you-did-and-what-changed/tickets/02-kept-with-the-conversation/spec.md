# Ticket 02 · What the person did is kept with the conversation

Feature: `analysis-preview-in-conversation` · Epic: `01-what-you-did-and-what-changed` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/backend/SKILL.md`
- `docs/modules/01-conversation/conversation-turn-summary/brief.md`, "Contracts and data"
- `services/assistant/README.md`; `services/assistant/src/conversation/` (`conversation-store.ts`, `turn.ts`, `get-conversation/`, `infrastructure/postgres-conversation-store.ts`); `services/assistant/migrations/` (the next number after the last one on the branch)
- `docs/decisions/0018-assistant-contract.md`; `apps/web/src/services/assistant/assistant.contract.ts`

## Requirement

The Assistant service keeps, per conversation, the **actions** of the person: what they did with a button, outside of a message. Use case `RecordConversationAction`.

- `POST /conversations/{id}/actions` records one and answers 201 with it. `GET /conversations/{id}` returns `actions`, oldest first, beside `turns`.
- An action has an id, the time, `afterTurnId` (the last turn there was when it was pressed, null with no turn), what was done and the ordered list of changes it made.
- What was done is one of two typed forms: a control by its words (`{"kind":"chose","control":"Save to Library"}`), or a part added (`{"kind":"added","part":"table"}`, with `table`, `chart` or `number`).
- A change is typed, never a finished sentence: its kind (saved to the Library, playbook started, playbook published, part added, part taken out) with the data its line needs (names, version number, Organization, ids, whether it was installed). Unknown kinds are refused.
- The context of the next turn tells the Assistant the actions since the turn before, in plain words.
- The service records an action made inside itself (epic 03) through the same use case.

## Acceptance

1. A valid POST answers 201 with id, time and `afterTurnId`; the next GET returns it in `actions`.
2. Two actions come back in the order they were recorded, also after the service restarts.
3. A POST with an unknown kind, or with no control words, answers 400 and records nothing.
4. A conversation of another Organization or another person answers as the other routes do, 404, and records nothing.
5. A conversation with no actions returns `actions: []`.

## Constraints

- Organization and person scoping as in the other routes of a conversation.
- No backfill of old conversations.
- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- The web
- Any line derived from versions

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
