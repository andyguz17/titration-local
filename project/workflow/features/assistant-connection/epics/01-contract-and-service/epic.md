# Epic 01 · Contract and service

Feature: `assistant-connection` · Status: see `state.json`

## Goal

`services/assistant` offers everything the dock will need, and someone with curl can see it: a conversation is created with its title and origin and listed for its Organization; a turn streams the Assistant's reasoning, its steps, its text and, when a tool used data, its sources; the turn is stored with its status, thinking and steps and read back whole; a running turn can be stopped and keeps what arrived; every request carries a correlation id that comes back in errors and logs; one structured line per turn says what happened, never what was said. The contract is written down first as ADR 0015.

## Why this is one testable unit

Every outcome is an HTTP response or a log line: `curl -N` shows the events as they arrive, `GET` shows what was stored, the service terminal shows the log line. No web app is involved.

## Start

```sh
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
```

Run from the worktree root with `ANTHROPIC_API_KEY` exported in the shell (the scenarios that need an answer say so). Docker must be running. Ready when: `GET http://localhost:3010/health` answers 200 with `"database":"available"` and `"model":{"configured":true,...}`.

Headers used below, on every request: `X-Organization-Id: northgate-health`, `X-User-Id: andy`, `X-User-Role: editor`, `X-Correlation-Id: <any id>`.

## Scenarios

### S1 · A conversation is created and listed

- Given: the service is up
- When: `POST /conversations` with `{"origin":{"path":"/","label":"Home"}}`, then `GET /conversations`
- Then: the POST answers 201 with `id`, `title` `"New conversation"`, `origin`, `createdAt`, `updatedAt`; the GET answers 200 with that conversation first in `conversations`, `turnCount` 0; the same GET with `X-Organization-Id: other-org` answers an empty list

### S2 · A turn streams reasoning, text and done, and is stored

- Given: S1's conversation; `ANTHROPIC_API_KEY` set
- When: `curl -N -X POST /conversations/<id>/turns` with `{"text":"What does Titration do?","context":{"page":{"path":"/","label":"Home"}}}`
- Then: the stream begins with `event: turn` (`id`, `seq` 1), carries at least one `thinking` or `text` event, ends with `event: done` whose `status` is `answered` and `thinkingMs` is a number; no `sources` event is sent; afterwards `GET /conversations/<id>` shows `title` as the question's first 40 characters and one turn with `status` `answered`, the `answer` text, `thinking` (string, possibly empty), `steps` (array), `sources` `null`, `thinkingMs`

### S3 · Stop keeps what arrived

- Given: a turn started as in S2 with a question that takes a few seconds ("Explain, in ten paragraphs, what a pending laboratory test at discharge is")
- When: within two seconds, `POST /conversations/<id>/turns/<turnId>/stop`
- Then: the stop answers 202 `{"status":"stopped"}`; the stream ends with `event: done` and `status` `stopped` within one second; `GET /conversations/<id>` shows the turn with `status` `stopped` and the partial `answer`; stopping it again answers 409 `turn_not_running`

### S4 · Errors carry the correlation id, logs carry ids and never text

- Given: S2 was run with `X-Correlation-Id: corr-42`
- When: `POST /conversations/<id>/turns` without `X-Organization-Id`; then read the service terminal
- Then: the response is 400 `{"code":"missing_header","message":...,"correlationId":"corr-42"}` with the header `X-Correlation-Id: corr-42`; the terminal has one `assistant.turn` JSON line for S2 with `correlationId` `corr-42`, `organizationId`, `conversationId`, `turnId`, `durationMs`, `outcome` `answered`, and the words "Titration do" appear in no log line

### S5 · The old endpoint is gone and the README is true

- Given: the service is up
- When: `POST /conversations/<id>/messages`
- Then: 404; `services/assistant/README.md` describes `/turns`, `/stop`, `GET /conversations` and the events, and no longer `/messages`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-contract-adr` | S | none | ADR 0015: endpoints, headers, events, shapes, errors |
| `02-correlation-and-turn-logs` | M | `01-contract-and-service/01-contract-adr` | `X-Correlation-Id` in, out and in errors; the `assistant.turn` log line |
| `03-conversations-create-and-list` | M | `01-contract-and-service/02-correlation-and-turn-logs` | `POST /conversations`, `GET /conversations`, title and origin |
| `04-turn-storage` | L | `01-contract-and-service/03-conversations-create-and-list` | `turns` table and `POST /conversations/{id}/turns` replacing `/messages`; `GET /conversations/{id}` with turns |
| `05-thinking-steps-and-sources-events` | M | `01-contract-and-service/04-turn-storage` | `thinking`, `tool.*` with label and duration, `sources`; stored with the turn |
| `06-stop-turn` | M | `01-contract-and-service/05-thinking-steps-and-sources-events` | `POST .../turns/{turnId}/stop` |
