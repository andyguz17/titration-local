# Epic 04 · Opening from the Library

Feature: `library-page` · Status: see `state.json`

## Goal

Picking a name in the Library shows that analysis on the right as it is now, with an invitation and the suggestions of the answer that last changed it on the left; the first thing the person asks starts a new conversation about that analysis.

## Why this is one testable unit

It is one walk in the web: Library, pick a name, read the two columns, ask.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-page up
```

Open: `http://localhost:5874/library`. Ready when: the heading "Library" shows.

## Scenarios

### S1 · Open

- Given: an analysis the person made with the Assistant and saved to the Library; they remember the suggestions under the answer that made it
- When: they pick its name in the Library
- Then: the address is `/library/<id>`; the analysis shows on the right with its title, version and "Data as of"; the left reads "Ask about this analysis" and "Or say what to change. The page on the right updates as it is made." with those same suggestions under it; the menu is a rail; the Conversations page lists no new conversation

### S2 · Ask

- Given: S1
- When: they pick a suggestion or type a question and send
- Then: they land in a new conversation with the analysis still open on the right; the Assistant answers about that analysis; the conversation is listed in Conversations

### S3 · Change it from there

- Given: S2
- When: they ask for a change to the analysis
- Then: the analysis on the right becomes its next version; back in the Library the row shows the new version and is first

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-version-suggestions` | M | none | The turn that made the newest version, and a turn's suggestions by id |
| `02-open-analysis` | M | `03-library-page/02-page-and-table`, `04-open-from-library/01-version-suggestions` | `/library/<id>`: analysis, invitation, suggestions, rail |
| `03-first-message` | M | `04-open-from-library/02-open-analysis` | The first message starts a conversation about the analysis |
