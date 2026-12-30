# Epic 03 · The Assistant asks which saved analysis

Feature: `assistant-question-box` · Status: see `state.json`

## Goal

When several saved analyses answer a question and nothing says which one the person means, the Assistant asks once, in the question box of epic 01: one row per saved analysis that fits, and "New from the playbook" set apart. The person picks a row, or says which in the composer, and that analysis opens with today's data. "Open a different one", in the line that says which analysis was opened, brings the same question. No place offers a choice of version.

## Why this is one testable unit

A person with two or three analyses saved from the same playbook asks one question in a new conversation and sees the box, its rows and what opens after the pick. Everything is observed on the conversation page; nothing needs the code.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-question-box up
```

Open: http://localhost:6074. Ready when: the Start page shows the composer and the installed playbooks.

## Scenarios

The Assistant's own sentences (the question line, the line of why, the last part of each row) are never checked word by word; the product-drawn texts are.

### S1 · It asks when it cannot tell

- Given: three analyses saved to the Library that started from the same installed playbook, each changed in a different way, and a new conversation
- When: the person writes a question that playbook answers, without naming any of the three
- Then: a box titled "Which one do you want to work on?" shows with the tag "Needs your answer" and the label "3 saved"; it has one row per saved analysis and, set apart under a hairline, "New from the playbook" with the playbook's name and version under it; no foot, no "Something else…"; nothing is open on the right

### S2 · Each row tells them apart

- Given: the box of S1
- When: the person reads the rows
- Then: each row shows the name of the analysis and a second line with four parts separated by " · ": "Yours" (or the name of the person who saved it), "version N" with the latest number of that analysis, the date of that version, and a few words of what sets it apart

### S3 · The composer while it waits

- Given: the box of S1
- When: the person looks at the composer
- Then: its placeholder reads "Or say which one in your own words" and the line under it reads "The Assistant is waiting for your answer above", with no count

### S4 · Pick a saved one

- Given: the box of S1
- When: the person picks the row of one saved analysis
- Then: the box is replaced by the person's bubble with "Which one do you want to work on?" in small type and the name picked under it; that analysis opens on the right with "Saved" in its header, on its latest version; the Library still lists three analyses and that one on the same version

### S5 · New from the playbook

- Given: the box of S1 in another new conversation
- When: the person picks "New from the playbook"
- Then: a new analysis from the playbook opens on the right, not saved; the three saved analyses are unchanged in the Library

### S6 · In the person's own words

- Given: the box of S1 in another new conversation
- When: the person writes in the composer words that describe one of the three (for example the part of its name that the others do not have) and sends
- Then: that analysis opens on the right, the same as picking its row

### S7 · It does not ask when it can tell

- Given: the three saved analyses and a new conversation
- When: the person writes a question that names one of them
- Then: that analysis opens with no box

### S8 · Never a version

- Given: a saved analysis with more than one version among the three
- When: the box shows, and after a row is picked
- Then: no row and no later question offers a version; the row says the latest version and picking it opens that version

### S9 · Open a different one

- Given: an analysis opened by a free question, with the line "Opened <name>, your saved analysis, on version N · Open a different one"
- When: the person chooses "Open a different one"
- Then: the tag "You chose Open a different one" shows on the person's side and the same box shows, with a row for every saved analysis that fits, the open one included, and "New from the playbook"; picking another row opens that analysis on the right

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-which-one-question` | M | `01-question-box/04-box-in-the-conversation`, `02-saved-analysis-opens/04-saved-work-first-guideline` | The question through the box, its rows from the saved analyses that fit, picking opens or starts new |
| `02-open-a-different-one` | S | `03-asks-which-saved/01-which-one-question`, `02-saved-analysis-opens/03-opened-line-and-composer-line` | The link in the "Opened …" line starts a turn that brings the same question |
