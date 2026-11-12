# Epic 02 · Ask and unavailable

Feature: `assistant-panel` · Status: see `state.json`

## Goal

A person starts conversations and asks questions. New conversation opens a tab with the composer ready and a chip naming the current page; the question becomes the first turn and gives the conversation its title; because nothing is connected, the panel says so under the question and the composer stays usable. Tabs switch and close, the list reopens a conversation, everything is back after a reload, and a question typed in the palette's Ask row lands in a new conversation.

## Why this is one testable unit

All of it happens in the running web app, through the panel and the palette, and is observable on screen and after a reload. No service is called.

## Start

```sh
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184. Ready when: the Shell shows the sidebar and the topbar with "Ask or search".

## Scenarios

### S1 · New conversation and unavailable

- Given: the panel is open on Home, no conversations
- When: the person clicks New conversation, types "How many runs failed this week?" and sends
- Then: a tab "How many runs failed this week?" appears and is active; the question is shown as the first turn; the context chip reads "Home"; under the question the panel says "The Assistant is not connected yet. Your question is kept in this conversation."; the composer is empty, focused and usable

### S2 · Tabs

- Given: one conversation exists
- When: the person clicks New conversation, sends "Compare Q3 with Q2", then clicks the first tab, then closes the second tab with its ×
- Then: two tabs, then the first conversation's question is shown, then one tab remains; All conversations lists both conversations, the closed one without "open ·"

### S3 · History survives

- Given: two conversations are open as tabs and the second is active
- When: the person reloads
- Then: both tabs are back, the second is active with its question and the unavailable explanation, and the All conversations list shows both with their titles, last activity and "Home · 1 message"

### S4 · From the palette

- Given: the panel is closed
- When: the person presses Ctrl+K, types "Which sources stopped receiving?" and chooses the Ask row
- Then: the panel opens on a new tab titled "Which sources stopped receiving?" with the question as the first turn and the unavailable explanation under it

### S5 · From the list

- Given: the panel shows All conversations
- When: the person types a question in the composer under the list and sends
- Then: a new conversation opens as a tab with that question as its first turn

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-send-turn-service` | S | `01-dock-and-list/01-assistant-store` | `sendTurn` in the web services layer, returning the unavailable result |
| `02-composer-and-context-chip` | M | `02-ask-and-unavailable/01-send-turn-service`, `01-dock-and-list/02-dock-in-shell` | Composer, page chip, question as a turn, unavailable explanation, title |
| `03-conversation-tabs` | M | `02-ask-and-unavailable/02-composer-and-context-chip`, `01-dock-and-list/03-all-conversations-list` | Tabs, New conversation, switching, ×, opening from the list |
| `04-palette-ask-handoff` | S | `02-ask-and-unavailable/02-composer-and-context-chip` | The palette Ask row sends its text into a new conversation |
