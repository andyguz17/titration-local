# Epic 02 · The new menu

Feature: `shell-frame` · Status: see `state.json`

## Goal

The application shows the menu of the conversation-first product. What works is live (Tasks, Data, Admin, collapse), what does not exist yet is painted disabled, Recent lists the newest conversations, and the pages of the earlier design still open at their addresses.

## Why this is one testable unit

Everything is seen in the browser on the running application: the entries, which ones respond, where they lead, and the addresses of the earlier pages.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py shell-frame up
```

Open: http://localhost:5274. Ready when: the menu shows "New conversation".

## Scenarios

### S1 · The menu

- Given: the application open
- When: the person reads the menu from top to bottom
- Then: New conversation, Search, Library, Playbooks, Tasks, then Recent with See all, then Data, Admin and Collapse menu at the foot. New conversation, Search, Library, Playbooks and See all are dimmed and do nothing when pressed. Tasks carries no number

### S2 · Where the live entries lead

- Given: the menu
- When: the person presses Tasks, then Data, then Admin
- Then: Tasks opens and is marked; Data opens Sources and is marked; Admin opens Credentials and is marked

### S3 · Earlier pages by address

- Given: the application
- When: the person types http://localhost:5274/analyses, then /reports, then /data/monitoring
- Then: each page opens as before; on Analyses and Reports no entry of the menu is marked; on Monitoring, Data is marked

### S4 · Recent

- Given: at least six conversations (made before with the Assistant panel, Ctrl J)
- When: the person looks at Recent and presses a row
- Then: five rows, the newest first, each with the conversation's title on one line; pressing a row does nothing

### S5 · Collapse and expand

- Given: the full menu
- When: the person presses Collapse menu, reloads the page, then presses Expand menu
- Then: the menu becomes a rail of icons and stays a rail after the reload; Expand menu shows it full again. Ctrl B does the same

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-entries-and-routes` | M | none | The entries of the new menu; earlier pages keep their routes; ADR 0013 amended |
| `02-app-menu` | M | `02-menu/01-entries-and-routes` | The menu as drawn, with disabled entries, the foot and the collapse control |
| `03-recent` | S | `01-ui-frame-parts/03-sidebar-recent`, `02-menu/02-app-menu` | Recent with the five newest conversations |
