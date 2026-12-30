# Epic 02 · The studio and the draft

Feature: `playbook-studio` · Status: see `state.json`

## Goal

A person can start making a playbook on purpose, leave, find it again and throw it away. Save as playbook on an analysis the Assistant made puts the same conversation in the studio with that analysis as the first piece; New playbook on the Playbooks page opens a new conversation in the studio with only the Guide. The draft is kept for the Organization, bound to its conversation: reopening the conversation shows the studio as it was, the Playbooks page lists the draft with the tag Draft and Continue, and the bin beside Close (or asking the Assistant) discards it and leaves an ordinary conversation with its analyses. The Assistant knows when a conversation is in the studio. What the views show inside (the pieces, the Guide, Source, About) and Publish come with the later epics.

## Why this is one testable unit

It is one walk in the web and a few requests: press Save as playbook on an analysis, see the studio's header and the line under the composer, reload, find the draft under Playbooks, press Continue, press the bin and confirm. The service side is reachable with plain HTTP requests against `http://localhost:5762` (`/playbook-drafts`), listed in `http://localhost:5762/openapi/v1.json`.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-studio up
```

Open: `http://localhost:5774`. Ready when: the home page shows its composer.

## Scenarios

### S1 · From an analysis

- Given: a conversation with an analysis the Assistant made from the data, with no playbook
- When: the person presses Save as playbook in the analysis's header
- Then: the same conversation is in the studio, with no navigation: the panel on the right is named after the analysis and reads "Playbook · draft, not published", with Page, Try it (disabled), About, Source, Publish, the bin and Close; under the composer the line reads "You are making a playbook. Nothing is published until you choose Publish."; the conversation says "Making a playbook from <the analysis's title>"

### S2 · Leave and come back

- Given: a conversation in the studio
- When: the person goes to another page and opens the conversation again
- Then: the studio is on the right as before, with the line under the composer

### S3 · From nothing

- Given: the Playbooks page
- When: the person presses New playbook
- Then: a new conversation opens in the studio: the panel is titled "New playbook", says "No pieces yet" / "Ask for an analysis in the conversation. It shows here as the first piece.", and the conversation says "Making a new playbook"

### S4 · The draft on Playbooks

- Given: a draft exists
- When: the person opens Playbooks, picks Drafts, and selects the draft
- Then: the draft is a row of the same list with the tag "Draft"; Drafts shows its count; the search finds it; its detail reads "Draft, not published · made at Northgate Health · last changed …" with the note "Not published yet" / "Continue opens its conversation, where it is made and published."; Continue opens the conversation in the studio

### S5 · Discard

- Given: a conversation in the studio that started from an analysis
- When: the person presses the bin, reads "Discard this playbook?" / "The Guide and the working notes are deleted. The analyses and reports stay in this conversation.", and presses Discard (Cancel only closes the question)
- Then: the conversation is an ordinary one: no line under the composer, the analysis is back on the right with Save as playbook, and the draft is no longer on Playbooks

### S6 · Asking does not start a playbook

- Given: a conversation with an analysis and no draft
- When: the person types "Make a playbook from this analysis"
- Then: no draft exists afterwards; a playbook starts only with Save as playbook or New playbook

### S7 · Only this Organization

- Given: a draft of Northgate Health
- When: another Organization asks the service for it
- Then: it answers 404, and the catalog (`GET /playbooks`) of either Organization is the same as before the draft existed

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-draft-store` | L | none | The draft as a stored thing of an Organization, one per conversation: start (from an analysis or from nothing), get, list, discard, removed with its conversation; ADR 0038 amended |
| `02-assistant-tools-and-context` | M | `02-studio-and-draft/01-draft-store` | MCP tools to start, read and discard a draft; the turn context says the conversation is in the studio; the studio skill; the Assistant cannot start a draft |
| `03-studio-mode-in-conversation` | M | `02-studio-and-draft/01-draft-store` | Save as playbook, the studio panel and its header, `?playbook=<draftId>`, the line under the composer, the conversation line, coming back |
| `04-drafts-in-playbooks` | M | `02-studio-and-draft/01-draft-store` | New playbook enabled, drafts in the Playbooks list with the tag Draft, the Drafts filter, the draft's detail and Continue |
| `05-discard` | S | `02-studio-and-draft/03-studio-mode-in-conversation` | The bin beside Close, the confirmation in place, the conversation ordinary again |

Derived copy to raise as pending rows

- `The playbook could not be started. Nothing was changed; try again.`: starting a draft fails, from Save as playbook (ticket 03) and from New playbook (ticket 04). No board draws it; it follows the failed save to the Library.
- The row of the draft under the conversation line (`<name>` / `Playbook`, `Playbook · open on the right`), which reopens the studio after Close (ticket 03). No board draws it; it is the row an analysis leaves under an answer.
- `This playbook does not exist.` and `This playbook could not be loaded.` / `Nothing was lost. Try again in a moment.` / `Try again` in the studio panel, and its loading form (ticket 03; pending row 297). Taken from the analysis panel.
- `Guide only` as the list line of a draft with no analysis and no report, and a draft's line with no topic (ticket 04). `Playbooks-Draft` draws "Patient safety · 1 analysis · 1 report".
- `Always` under `Guide for the Assistant` in a draft's detail when no question is open (ticket 04). Taken from the strip of `Studio-Empty`.
- `Could not discard` / `Nothing was deleted. The draft is as you left it.` / `Try again` when discarding fails (ticket 05). No board draws it; it follows `Studio-Publish-Failed`.
- The `Drafts` filter with the count `0` on the Playbooks boards that have no draft (epic 01 draws it; ticket 04 builds it).
