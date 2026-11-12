# Epic 02 · Web connection

Feature: `assistant-connection` · Status: see `state.json`

## Goal

The dock talks to the service. A person asks a question and sees "Connecting…", then "Thinking…" with the Assistant's last thought, then the answer growing; Send is Stop while it works and Stop keeps what arrived; every answered turn shows "Thought for N s", which opens to the reasoning and the steps; a turn that fails says so in one line with Retry; the sources line appears only when the service sent sources; when the service is unreachable the question stays "Not sent", the panel explains, and a bar under the topbar says "Reconnecting to the Assistant…" until the service answers again.

## Why this is one testable unit

Everything is on screen in the running web app with the service beside it, and the Unavailable scenario is produced by stopping the service. No code is read; the artboards `Assistant-Connecting`, `Assistant-Thinking`, `Assistant-Tool`, `Assistant-Answered`, `Assistant-Stopped-Failed` and `Assistant-Unavailable` on the Shell canvas say what to expect.

## Start

```sh
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

From the worktree root, `ANTHROPIC_API_KEY` exported, Docker running. Open: http://localhost:5184. Ready when: the Shell shows the sidebar and the topbar, and `http://localhost:3010/health` answers with `"database":"available"` and `"configured":true`.

## Scenarios

### S1 · An answer streams, with its thought

- Given: the app on Home, the panel opened with Ctrl+J, a new conversation
- When: the person types "What does the pending rate measure?" and presses Enter
- Then: under the question a small grey line with a spinner reads "Connecting…", then "Thinking…" (with a one-line italic thought under it when the model emits one), the Send button has become Stop; the answer text then grows under a folded line "Thought for N s"; when it ends Send is back, and there is no sources line

### S2 · The thought opens

- Given: S1 is answered
- When: the person clicks "Thought for N s"
- Then: it opens in place to the reasoning text (or stays empty when the model emitted none) and a list of steps with their time; a second click folds it

### S3 · Stop

- Given: a long question is sent ("Write twenty numbered paragraphs about pending tests")
- When: the person clicks Stop while the text grows
- Then: the text stops growing within a second, "Stopped" appears under it in grey, Send is back; the partial text stays after a reload

### S4 · Failed and Retry

- Given: the service runs without `ANTHROPIC_API_KEY` (second instance on port 3011 pointed by the web proxy, or the first restarted without the key)
- When: the person asks anything
- Then: one red line under the question reads "Failed · the Assistant could not answer right now · Retry"; clicking Retry sends the same question again as a new turn

### S5 · Unavailable and back

- Given: the service process is stopped
- When: the person asks "Hello"
- Then: the question shows "Not sent · the Assistant is not connected", the panel body says "The Assistant is not connected" with the one-line explanation, a bar under the topbar reads "Reconnecting to the Assistant…", the Ask field and Ctrl+K still work; when the service is started again the bar disappears within 20 seconds without a reload and the next question is answered

### S6 · Vocabulary and nothing invented

- Given: any answered turn
- When: the person reads the panel
- Then: no "chat", no model name, no token counts anywhere; a turn without data has no sources line

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-streaming-http-client` | M | `01-contract-and-service/01-contract-adr` | `assistantHttp.stream(...)`: SSE reading in the one fetch wrapper |
| `02-assistant-service-and-store` | M | `02-web-connection/01-streaming-http-client`, `01-contract-and-service/06-stop-turn` | Service functions for the contract; the store wired to them; browser history reduced to dock state |
| `03-working-line-and-stop` | M | `02-web-connection/02-assistant-service-and-store` | `WorkingLine` and `ComposerStop` in the library; the dock shows Connecting, Thinking with the last thought, Consulting; Stop |
| `04-thought-stopped-failed` | M | `02-web-connection/03-working-line-and-stop` | `Thought` and `TurnStatus` in the library; folded and opened thought; Stopped; Failed with Retry |
| `05-sources-line` | S | `02-web-connection/04-thought-stopped-failed` | The sources line only from the `sources` event, with the decided words |
| `06-unavailable` | M | `02-web-connection/04-thought-stopped-failed` | `NoticeBar` in the library; Not sent, the panel explanation, the bar, the health probe |
