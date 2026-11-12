# Epic 01 · Assistant answers

Feature: `assistant-strands-harness` · Status: see `state.json`

## Goal

A person sends a message to a conversation of the Assistant service and sees the reply stream back, produced by Claude through the Anthropic API via the Strands harness. The conversation is remembered: a second message refers to the first, and the history survives a restart of the service. Without an API key the service still starts, says so in `/health`, and answers messages with a clear "unavailable". Every model call leaves a structured log line without message text, and the decision to use Strands is recorded as ADR 0010.

## Why this is one testable unit

Everything is observable with `curl` against `http://localhost:3000`: the health JSON, the SSE stream of a message, the stored history, and the service log in the terminal. No UI and no other service is needed.

## Start

```sh
pnpm install
dotnet user-secrets set "Parameters:anthropic-api-key" "<your key>" --project apphost/apphost.cs
cd apphost && aspire run
```

Run the `dotnet user-secrets` line from the repository root. Docker must be running: conversations live in PostgreSQL (epic 03), so the Assistant is started by Aspire, not with `pnpm dev` alone. Open the dashboard at `https://localhost:17040`. Ready when: `http://localhost:3000/health` answers 200 with `"status":"ok"`, `"model":{"configured":true,...}` and `"database":"available"`.

For the degraded scenario (S6) start a second instance alone, in a shell where `ANTHROPIC_API_KEY` is not set, on another port: `PORT=3107 pnpm --filter @titration/assistant dev` (or `node services/assistant/dist/main` after a build). That instance has no database, which is fine: the model check answers 503 `assistant_unavailable` first.

## Scenarios

### S1 · Health tells whether the model is configured

- Given: the service runs with `ANTHROPIC_API_KEY` set
- When: `GET http://localhost:3000/health`
- Then: 200 with `"status":"ok"`, `"service":"assistant"`, `"model":{"configured":true,"id":"claude-haiku-5-5"}`. `GET /` answers 404 (the generator's Hello World is gone)

### S2 · A message streams back

- Given: the service runs with the key set
- When: `curl -N -X POST http://localhost:3000/conversations/demo-1/messages -H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -d "{\"text\":\"Reply with exactly the word READY and nothing else.\"}"`
- Then: the response is `text/event-stream`; one or more `event: text` lines arrive whose `data` deltas concatenate to a reply containing `READY`; the stream ends with one `event: done` whose data carries `model`, `inputTokens` and `outputTokens` as numbers

### S3 · The conversation remembers

- Given: S2 was run
- When: a second POST to the same conversation with the same headers and text `What single word did you reply with in your previous message? Answer with that word only.`
- Then: the concatenated `text` deltas contain `READY`

### S4 · The history is stored and survives a restart

- Given: S3 was run
- When: restart the `assistant` resource (dashboard, or `aspire resource assistant restart`), wait for health 200, then `GET http://localhost:3000/conversations/demo-1` with the same two headers
- Then: 200 with `id` `demo-1`, `organizationId` `northgate-health`, `userId` `andy` and a `messages` array of four entries alternating `role` `user` and `assistant`, each with `text` and `createdAt`

### S5 · Headers and ownership

- Given: the service runs
- When: `GET /conversations/demo-1` without headers; then with `X-Organization-Id: other-org` and `X-User-Id: andy`
- Then: the first answers 400 with `"code":"missing_header"`; the second answers 404 with `"code":"conversation_not_found"`

### S6 · Degraded without a key

- Given: the second instance of the Start section runs on port 3107 in a shell without `ANTHROPIC_API_KEY`
- When: `GET http://localhost:3107/health`, then the POST of S2 against `http://localhost:3107`
- Then: health answers 200 with `"model":{"configured":false}`; the POST answers 503 with `"code":"assistant_unavailable"`; the terminal shows one warning line at start-up saying the model is not configured

### S7 · Log lines carry ids, never text

- Given: S2 was run
- When: look at the service terminal
- Then: one structured line for the model call with `conversationId` `demo-1`, `organizationId` `northgate-health`, `userId` `andy`, `model`, `inputTokens`, `outputTokens`, `durationMs` and `outcome` `ok`; the word `READY` does not appear in any log line

### S8 · The decision is recorded

- Given: the repository checkout
- When: open `docs/decisions/0010-strands-harness-for-the-assistant.md` and `docs/decisions/README.md`
- Then: the record exists with Status Proposed, the four fixed sections, and the index table has a row for 0010

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-typed-configuration-and-health` | M | none | Typed configuration from env, `/health` with the model state, Aspire secret parameter, Hello World removed |
| `02-send-message-stream` | L | `01-typed-configuration-and-health` | Strands harness with Anthropic, `POST /conversations/{id}/messages` over SSE, required headers, 503 when unavailable, file sessions, base prompt, built-in tools and memory off |
| `03-get-conversation` | S | `02-send-message-stream` | `GET /conversations/{id}` with the stored history; 404 across Organizations |
| `04-model-call-logging` | S | `02-send-message-stream` | One structured log line per model call and per tool call, no message text |
| `05-decision-record-strands` | S | `02-send-message-stream` | ADR 0010 and its index row |
