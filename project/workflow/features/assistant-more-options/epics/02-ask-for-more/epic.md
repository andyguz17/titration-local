# Epic 02 · Ask for more with a sentence

Feature: `assistant-more-options` · Status: see `state.json`

## Goal

With options waiting, the person writes a sentence, presses "More options" and gets a new page of options in the same block, while the earlier page keeps its ticks; the counts on the buttons say what will be added, and adding from any page adds what they say.

## Why this is one testable unit

Everything happens in the conversation page: the person types, presses, reads the block inside the analysis and the conversation on the left.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-more-options up
```

Open: http://localhost:5774. Ready when: the page shows the start of a new conversation.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · More, from a sentence

- Given: an analysis at Version 1 and options waiting, one option ticked
- When: the person writes "show me other kinds of chart" in the field under the options and presses "More options"
- Then: within moments a new page shows with a loader in the place of the options and a second dot, long and in the accent colour; then new options appear on it; the conversation shows "More options asked: “show me other kinds of chart”" and an answer from the Assistant; the version line still reads "Version 1"

### S2 · What was chosen is kept

- Given: the second page shown
- When: the person presses the first dot
- Then: the first options show again and the one ticked before is still ticked; above the buttons a line reads "1 chosen" with its name

### S3 · The counts tell the truth

- Given: one option ticked on the first page, the second page in view
- When: the person reads the buttons, then ticks one option of the second page
- Then: the middle button reads "Add these N + 1 chosen" with N the options in view; after the tick the primary reads "Add the 2 chosen" and the line "2 chosen" names both

### S4 · Adding from the second page

- Given: two chosen across the two pages
- When: the person presses "Add the 2 chosen"
- Then: the block is gone, the version line reads "Version 2" and the page shows both

### S5 · Nothing written

- Given: options waiting and the field empty
- When: the person looks at "More options"
- Then: it is disabled; it becomes enabled when a word is typed

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| ``01-more-in-the-same-choice`` | M | none | The service takes a request for more and adds a set to the same choice |
| ``02-ui-pages-and-chosen`` | M | none | The block of `@helios/ui`: pages, dots, the chosen line, the counts, the field enabled |
| ``03-frame-and-store`` | M | 01, 02 | The web sends the request, shows the sets, keeps the ticks and writes the line in the conversation |
| ``04-drawing-and-failure`` | S | 03 | The page while the options are drawn, and the request that fails |
