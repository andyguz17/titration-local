# Epic 01 · Design folded: options inside the analysis

Feature: `assistant-options` · Status: see `state.json`

## Goal

The canvas sources, the rule of block 6, the module brief and the feature brief describe options shown inside the analysis in the place where they will go, with Cancel, and the two states that follow (chosen, cancelled). The pictures of the feature brief show the new boards.

## Why this is one testable unit

Someone who cannot read code opens the regenerated boards and the briefs and reads the same decision in all of them; the artboard check is clean.

## Start

No server is needed. Work in `/home/andres/Helios/titration/.claude/worktrees/assistant-options`.

## Scenarios

### S1 · Board A20 draws the options in place

- Given: the regenerated `docs/design/mockups/conversation-first/project/Options.dc.html`
- When: it is opened
- Then: the analysis (filters, title, numbers, trend) is above a dashed block labelled "The Assistant is waiting for your choice · not in the analysis yet", the table of tests is below it, the foot has Cancel, Add all and Add the 2 chosen, and the text "Back to the analysis" is nowhere

### S2 · The two states that follow are drawn

- Given: the project folder
- When: `Options-Chosen.dc.html` and `Options-Cancelled.dc.html` are opened
- Then: the first shows Version 2 with the two charts in that place; the second shows Version 1 with no block

### S3 · The briefs agree

- Given: the feature brief and the Analysis module brief
- When: they are read
- Then: neither says the options take the place of the analysis nor names Back to the analysis as current behaviour; both name Cancel

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| ``01-boards-in-place`` | M | none | Generator, boards and rule of block 6 |
| ``02-briefs-and-pending`` | S | `01-design-fold/01-boards-in-place` | Feature brief, module brief, artifacts registry, pending row, pictures |
