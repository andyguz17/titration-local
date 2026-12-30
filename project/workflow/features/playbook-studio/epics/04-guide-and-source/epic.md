# Epic 04 · The Guide and Source

Feature: `playbook-studio` · Status: see `state.json`

## Goal

The expert asks for the Guide and the Assistant drafts it from the pieces: when to use the playbook, its definitions, how to read the result, what it does not cover and examples. Each section says whether it was written from the pieces or waits for the expert, and each question only the expert can answer is marked where it belongs. The expert answers in the Conversation; that part of the Guide changes and is marked `Changed`. How the pieces work is not in the Guide: the Assistant keeps it in its working notes, which the expert can read under Source with every other file of the playbook, and Download gives the playbook as one file with the files a native playbook has.

## Why this is one testable unit

It is one walk in a studio Conversation: ask for the Guide, read it on the right, answer a question, open Source, press Download. Everything is seen in the panel and read back from `GET /playbook-drafts/{id}/guide`, `GET /playbook-drafts/{id}/files` and the downloaded file.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-studio up
```

Open: `http://localhost:5774`. Ready when: the home page shows its composer.

## Scenarios

### S1 · Before the Guide

- Given: a draft with an analysis and no Guide yet
- When: they pick `Guide for the Assistant` in the strip
- Then: the panel reads `Ask for the Guide once the pieces are there.`

### S2 · The Guide asks

- Given: a draft with an analysis
- When: they send `Now write the guide` and pick `Guide for the Assistant`
- Then: the note `Read by the Assistant every time this playbook is used. People who use the playbook do not see it.` shows; under it the five sections `When to use it`, `Definitions`, `How to read the result`, `What it does not cover`, `Examples`, each with its status (`Written from the pieces`, `1 question for you`, `2 questions for you`), and each question shown in place as `Question for you: …`

### S3 · The expert answers

- Given: a Guide with a question open
- When: they answer it in the Conversation
- Then: that part of the Guide reads differently and carries `Changed`; the section's status becomes `Answered by you` when it has no question left; the count of open questions of the draft goes down by one; after the next turn that writes to the Guide the earlier `Changed` marks are gone

### S4 · A question that does not apply

- Given: a Guide with a question open
- When: they say it does not apply
- Then: the question is gone from the Guide and no longer counts as open

### S5 · Working notes under Source

- Given: the Guide on screen
- When: they press `See them in Source` at the foot of the Guide
- Then: Source opens on `Working notes`: the file tabs read `Guide`, `Working notes`, one `Page · <analysis>` per analysis, one tab per calculation with `SQL` or `Python`, and `Report layout` for a report; the text has line numbers and cannot be typed into

### S6 · Download

- Given: Source open
- When: they press `Download` at the right of the file tabs
- Then: one compressed file is saved; unpacked it holds `playbook.json`, `guide.md`, `working-notes.md`, `requirements.json`, `analyses/<name>/page.jsx`, `analyses/<name>/calculations.json`, `analyses/<name>/calculations/`, `views/` and, with a report, `reports/<name>/report.md`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-guide-parts-ui` | M | none | `GuideSection`, `GuideQuestion`, `ChangedMark` in `@helios/ui`; stories and tests |
| `02-guide-store-and-tools` | L | `03-pieces/02-analysis-as-piece` | The Guide in the draft: five sections, statuses, questions and their states, Changed flags; `titration_write_playbook_guide`, `titration_answer_guide_question`; `GET /playbook-drafts/{id}/guide`; `guide.md`; what the Assistant knows about the Guide |
| `03-guide-view` | M | `04-guide-and-source/01-guide-parts-ui`, `04-guide-and-source/02-guide-store-and-tools` | The Guide piece in the web: sections, statuses, questions in place, Changed, the note and the foot line with `See them in Source` |
| `04-working-notes-source-download` | M | `04-guide-and-source/02-guide-store-and-tools` | `titration_write_playbook_notes`; Source with the playbook's files, read-only; `GET /playbook-drafts/{id}/files`; Download as one file with a native playbook's files |

## Derived copy to raise as pending rows

Texts no board draws, or that differ from a board; each is marked "derived" in its ticket.

- `Ask for the Guide once the pieces are there.`, the Guide piece before a Guide is drafted (`03-guide-view`).
- `Written from the pieces`, where the boards read "Written from the analysis" and "2 written" (`03-guide-view`).
- `Not written yet`, the status of a section with no entry (`03-guide-view`).
- `Question for the expert:`, the line of an open question in the `guide.md` of a draft (`02-guide-store-and-tools`).
- `# Working notes · <draft name>`, the working notes before the Assistant writes them (`04-working-notes-source-download`).
- `Page · <analysis title>`, where the board reads "Page · analysis", and `Report layout · <report title>` when a playbook has several reports (`04-working-notes-source-download`).
- `The playbook could not be downloaded. Try again.`, the failed Download (`04-working-notes-source-download`).
