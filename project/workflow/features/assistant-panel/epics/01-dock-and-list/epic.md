# Epic 01 · Dock and list

Feature: `assistant-panel` · Status: see `state.json`

## Goal

The Assistant has its place in the Shell. A person opens it with Ctrl+J (⌘J on macOS) or from the palette, sees a 460 px panel docked on the right beside the page, can make it wider and close it, and with no conversation open sees the All conversations list: search, the sections "On this page" and "Elsewhere", the empty state on first use and the footnote. Whether the panel was open and how wide it was survive a reload.

## Why this is one testable unit

Everything is visible in the running web app: a key press opens a panel, its buttons change its width or close it, the list shows its empty state and a reload restores the panel. No answer, no service.

## Start

```sh
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184. Ready when: the Shell shows the sidebar and the topbar with "Ask or search".

## Scenarios

### S1 · Open and empty

- Given: a first visit (browser storage for localhost:5184 cleared), on Home
- When: the person presses Ctrl+J
- Then: a panel named Assistant opens on the right, 460 px wide; the page is still visible to its left; the panel shows a search box "Search conversations", the empty state "No conversations yet" with "Ask about the page you are on and the conversation appears here.", and the footnote "Conversations are kept in this browser for each Organization, the latest 50."

### S2 · From the palette

- Given: the panel is closed
- When: the person opens the palette with Ctrl+K, leaves the field empty and chooses the Ask row
- Then: the palette closes and the Assistant panel opens on the All conversations list

### S3 · Wider and close

- Given: the panel is open
- When: the person clicks Make wider, then Close assistant, then presses Ctrl+J
- Then: the panel grows to 640 px, then disappears, then comes back at 640 px

### S4 · Remembered across a reload

- Given: the panel is open and wider
- When: the person reloads the page
- Then: the panel is open again at 640 px; after closing it and reloading, it stays closed

### S5 · Vocabulary

- Given: the panel is open
- When: the person reads every label, tooltip and placeholder in it
- Then: the words are Assistant, Conversation, New conversation, All conversations; "chat" appears nowhere

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-assistant-store` | M | none | Turn and conversation shape, the assistant store, persistence per Organization, limit 50 |
| `02-dock-in-shell` | M | `01-dock-and-list/01-assistant-store` | The panel in the Shell with Make wider, Close, Ctrl+J and the palette Ask row opening it |
| `03-all-conversations-list` | M | `01-dock-and-list/01-assistant-store`, `01-dock-and-list/02-dock-in-shell` | The list: search, sections, rows, empty state, footnote |
