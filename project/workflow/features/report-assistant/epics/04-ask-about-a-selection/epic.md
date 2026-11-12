# Epic 04 · Ask about a selection in a report

Feature: `report-assistant` · Status: see `state.json`

## Goal

In the Editor and in the Document, selecting a phrase, a number, a table or a figure offers Ask, and the Conversation opens with the starters of that kind. A change asked that way (Rewrite, Make it shorter, Replace) is confirmed once and lands as an unsaved change. Explain on a number answers in two short lines with its sources. Sections that have Conversations carry the ✦ N marker in the list and in the Document.

## Why this is one testable unit

A person selects text and numbers on a written section and uses what the bar and the Conversation offer; the bar, the starters, the changed text and the marker are read on the page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-assistant up
```

Open: `http://localhost:5274/reports`, then a report with a written section (write one by hand or with Draft with assistant). Ready when: the section shows text with a placed number.

## Scenarios

Each scenario is observable from the outside. A report's text is not saved in this feature (issue #210): do not reload the page in the middle of a scenario.

### S1 · A phrase

- Given: a written section in the Editor
- When: the person selects a sentence and presses Ask
- Then: the Conversation opens with "Ask about the selected text", "Answers stay here." and the starters Explain, Rewrite, Make it shorter

### S2 · Make it shorter

- Given: the Conversation from S1
- When: the person picks Make it shorter and confirms once
- Then: only that sentence changes, the numbers inside it are kept, the other sentences stay, and the section reads "Unsaved changes"

### S3 · A number

- Given: a placed number in the section
- When: the person selects it, presses "Ask about it" and picks Explain
- Then: the answer is two short lines on what the number is, followed by its sources

### S4 · The marker

- Given: the Conversations from S1 and S3
- When: the person looks at the Sections list and opens Document
- Then: the section shows ✦ 2 in the list and next to its title in the Document; pressing it lists its Conversations

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-selection-kinds` | M | `02-assistant-knows-the-report/02-report-pages-and-context` | The Report selection kinds in the Editor and the Document, and Ask about it on a number |
| `02-starters-by-kind` | S | `04-ask-about-a-selection/01-selection-kinds`, `03-assistant-writes-under-a-plan/02-report-page-tools` | The starters of each kind in the catalog and what each one does |
| `03-conversations-marker` | M | `04-ask-about-a-selection/01-selection-kinds` | The ✦ N marker on section rows and Document titles, shared with Analysis |
