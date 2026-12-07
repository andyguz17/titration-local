# Epic 04 · The Playbooks page

Feature: `playbook-install-and-use` · Status: see `state.json`

## Goal

A person opens Playbooks from the menu and sees the playbooks of the installation in a list and a detail: what each one answers, what it holds and whether the laboratory's data has what it needs. A playbook whose needs are met is installed and removed from the page, and one of its questions can be asked straight from there. Every state the artboards P1, P2, P11, P12, P13 and P14 draw exists.

## Why this is one testable unit

Everything is checked in the browser at one address, `http://localhost:5474/playbooks`, with the two sample playbooks the local stack loads. The person reads texts, tags and counts, presses Install, Remove and a question, and needs no knowledge of the code or of the service.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-install-and-use up
```

Open: `http://localhost:5474`. Ready when: the menu on the left shows "Playbooks" and the page answers.

## Scenarios

The two sample playbooks are the only ones in the catalog. Their names are whatever the page shows; the one whose data is complete is called "the ready sample" below (id `example-lab-reports-by-status`) and the other "the missing sample" (id `example-missing-data`).

### S1 · The catalog from the menu

- Given: nothing installed
- When: the person clicks "Playbooks" in the menu
- Then: the address is `http://localhost:5474/playbooks/<id of the first playbook by name>`, the menu entry is marked current, the head says "Playbooks" with "New playbook" disabled, the filter reads All 2, Installed 0, Available 2, the list has two rows (one tagged "Ready to install", one tagged "1 thing missing") and the detail of the first row is open with "Questions it answers", "What is inside" and "What it needs from your data"

### S2 · A playbook that is missing data

- Given: the Playbooks page
- When: the person clicks the row tagged "1 thing missing"
- Then: Install is disabled, the text "Your data is missing 1 thing" is next to it, and under "What it needs from your data" one line starts with "Not in your data yet."

### S3 · Install, try it, remove

- Given: the ready sample, not installed
- When: the person opens it, presses Install, clicks the first question under "Try it now", goes back with the browser and presses Remove
- Then: after Install the detail says "Installed just now" and offers Remove, the row tag is "Installed" and the filter reads Installed 1, Available 1; the question opens a new Conversation at `http://localhost:5474/conversations/<id>` whose first message is that question; after Remove the row tag is "Ready to install" again and the filter reads Installed 0, Available 2

### S4 · Browse playbooks from Start

- Given: `http://localhost:5474/`
- When: the person clicks "Browse playbooks"
- Then: the Playbooks page opens; back on Start the button of the composer still says "No playbooks"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ui-requirement-and-piece-lines` | S | none | The requirement line (also the page's flat notices) and the piece line in `@helios/ui`, with stories and tests |
| `02-list-and-detail` | M | `02-catalog-in-the-service/04-catalog-endpoints`, `04-playbooks-page/01-ui-requirement-and-piece-lines` | The page at `/playbooks` and `/playbooks/<id>`: head, list, filter, search, detail and its read states |
| `03-install-remove-and-try-it` | M | `04-playbooks-page/02-list-and-detail`, `03-install-and-remove/02-install-and-remove` | Install, its failure and unchecked states, Remove, and Try it now opening a Conversation |
| `04-menu-and-browse` | S | `04-playbooks-page/02-list-and-detail` | The menu entry enabled and "Browse playbooks" on Start wired |
