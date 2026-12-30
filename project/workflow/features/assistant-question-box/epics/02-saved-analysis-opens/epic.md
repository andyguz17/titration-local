# Epic 02 · A free question opens the saved analysis that fits

Feature: `assistant-question-box` · Status: see `state.json`

## Goal

A person who writes a question they already saved an analysis for gets their own work back. The Assistant opens the saved analysis in the conversation where the question was asked, on its latest version, with today's data, answers from it, and the turn's list of what changed says which one was opened. No new copy from the playbook is made, and opening makes no version.

## Why this is one testable unit

Everything is checked from the web and the Library: the person saves an analysis, asks the same question in a new conversation, and looks at the panel on the right, the line at the end of the turn, the line under the composer and the count of analyses in the Library.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-question-box up
```

Open: http://localhost:6074. Ready when: the Start page shows the composer.

## Scenarios

Data is made through the product: ask a question the data can answer, wait for the analysis, choose "Save to Library". Note its name and the version the version line shows. Call it "the saved analysis".

### S1 · The saved analysis opens

- Given: the saved analysis in the Library, and a new conversation with nothing open on the right
- When: the person writes the same question again
- Then: the panel on the right shows the saved analysis by its name with "Saved" in its header; the Library lists the same number of analyses as before the turn

### S2 · It says which

- Given: the turn of S1
- When: the answer ends
- Then: the list of what the turn changed, at the end of the turn, has one line with a check: "Opened **<name>**, your saved analysis, on version N · Open a different one", N being the version the Library shows for it; the name is the one in the header on the right; "Open a different one" is a link

### S3 · Today's data, the latest version

- Given: the turn of S1
- When: the person reads the version line of the panel
- Then: "Data as of" shows the current data date of the stack, the same one a newly made analysis shows; the version number is unchanged; the Library still lists the analysis on that version

### S4 · A change becomes the next version

- Given: the analysis opened from the question
- When: the person reads the line under the composer, then asks for a change
- Then: the line reads "You are working on your saved analysis. A change you ask for becomes version N+1."; after the change the version line says "Version N+1"

### S5 · After a reload

- Given: the turn of S1
- When: the person reloads the page
- Then: the turn shows the same "Opened ..." line and the same analysis is open on the right

### S6 · The conversation that made it still has it

- Given: the turn of S1
- When: the person opens the conversation where the analysis was made
- Then: the analysis is still there and opens on the right

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-library-facts-for-the-assistant` | S | none | Library items tell the latest version's sentence and date |
| `02-open-saved-in-this-conversation` | M | `02-saved-analysis-opens/01-library-facts-for-the-assistant` | A client tool opens a saved analysis here, latest version, today's data, no version made |
| `03-opened-line-and-composer-line` | M | `02-saved-analysis-opens/02-open-saved-in-this-conversation` | The line "Opened ... · Open a different one" and the line under the composer |
| `04-saved-work-first-guideline` | S | `02-saved-analysis-opens/02-open-saved-in-this-conversation` | The Assistant's guideline: saved work that fits is opened, never copied anew |
