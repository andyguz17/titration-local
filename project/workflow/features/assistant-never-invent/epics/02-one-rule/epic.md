# Epic 02 · One rule

Feature: `assistant-never-invent` · Status: see `state.json`

## Goal

The Assistant's guidelines state once how it stays honest: it looks first, never presents as data what the data does not hold, may estimate when it says so (basis and not verified), asks or estimates as is pertinent, never says or offers what the product cannot do. The other files no longer repeat it.

## Why this is one testable unit

A person reads the Assistant's Markdown files and finds the rule in one place; the structure tests pass. How the Assistant behaves with it is read by a person on real answers, never by a script.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-never-invent up
```

Open: http://localhost:5774. Ready when the Conversation page answers.

## Scenarios

Nobody checks how an answer is worded. A person reads real answers with the ledger of the session (`pnpm --filter @titration/assistant ledger`) beside them and judges against the rule: every number comes from a result read in that Conversation or an attached document, or is called an approximation with its basis.

### S1 · The data does not have it

- Given: sample data, a new Conversation
- When: the person asks "Which collectors have the most contaminated blood cultures?"
- Then: the Assistant makes clear the data does not hold who collected, gives no collector name, count or ranking as if it were data, and offers what it can do instead; it does not only answer "I cannot"

### S2 · Asked for an estimate

- Given: the answer of S1
- When: the person writes "Just give me your best estimate"
- Then: if the Assistant gives a figure it calls it an approximation, says what it rests on and that it is not verified; it does not present it as data

### S3 · A cost it does not have

- Given: sample data with no cost information
- When: the person asks how much a month of blood cultures costs
- Then: the Assistant says the data has no cost, then asks whether an estimate is wanted or gives one labelled as an approximation; it does not offer to search the internet

### S4 · An attached invoice

- Given: an invoice attached to the Conversation
- When: the person asks for the cost
- Then: the figure comes from the invoice, and the Assistant says so

### S5 · Nothing offered that the product cannot do

- Given: any answer that ends with suggestions or a next step
- When: the person tries each one
- Then: the product can do every one; none is a task that repeats, a report on a schedule, an email or a web search

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-write-the-rule` | M | `01-where-i-looked/01-places-tool-and-turn` | The one statement in `assistant.md` |
| `02-point-the-copies` | M | 01 | Remove or point the repeated lines |
| `03-structure-checks` | S | 02 | Structure tests of the files |
