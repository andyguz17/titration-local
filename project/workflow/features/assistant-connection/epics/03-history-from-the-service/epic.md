# Epic 03 · History from the service

Feature: `assistant-connection` · Status: see `state.json`

## Goal

Conversations belong to the service, not to one browser. All conversations lists what the service stored for the Organization, and opening one shows its turns as they were, thought and sources included, on any device.

## Why this is one testable unit

A private browser window is a second device: what it shows comes only from the service.

## Start

```sh
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

From the worktree root, `ANTHROPIC_API_KEY` exported. Open: http://localhost:5184. Ready when: the Shell shows and `http://localhost:3010/health` answers with `"database":"available"`.

## Scenarios

### S1 · Two conversations, seen from another device

- Given: two conversations were created and answered in one browser window ("Answer with the word one." and "Answer with the word two.")
- When: the person opens http://localhost:5184 in a private window, presses Ctrl+J and reads All conversations
- Then: both are listed with their titles, newest first, under "On this page" (both started on Home); the footnote reads "Conversations are kept by the Assistant for each Organization."

### S2 · A stored conversation reads the same

- Given: S1's private window
- When: the person opens "Answer with the word one."
- Then: the question, its answer, and "Thought for N s" (when the turn has reasoning or steps) are shown as in the first window; opening the thought shows the same reasoning

### S3 · Nothing kept in the browser

- Given: the first window
- When: the person clears the site's storage and reloads
- Then: All conversations still lists both

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-conversations-from-the-service` | M | `02-web-connection/06-unavailable` | All conversations and a conversation's turns come from the service; footnote and empty state follow |
