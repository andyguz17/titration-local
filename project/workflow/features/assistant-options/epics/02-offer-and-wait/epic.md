# Epic 02 · The Assistant offers options and waits

Feature: `assistant-options` · Status: see `state.json`

## Goal

The Assistant has a way to offer two to six options for the open analysis. The turn stops and waits for the person's choice, the offer is kept with the conversation and is still there after a reload, the analysis is not written, and the Assistant learns exactly what was chosen. An option that cannot be drawn never reaches the person.

## Why this is one testable unit

Someone without code knowledge asks an open question in the web and reads the conversation as the assistant service returns it: the last turn waits with the offer; after a reload it is the same; the list of versions of the analysis still has one.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options up
```

Open: http://localhost:5774. Ready when: the Start page shows the composer.

## Scenarios

### S1 · An open question leaves the turn waiting with an offer

- Given: an analysis on version 1 open on the right
- When: the person sends "Show me other ways to compare the genders"
- Then: the conversation read from the assistant service has its last turn `waiting`, with `waitingFor.kind` `options`, a question, a line and 2 to 6 options, each with a name and a "best for" line; the version line still reads Version 1

### S2 · The offer survives a reload

- Given: the turn waiting with an offer
- When: the page is reloaded
- Then: the same offer, with the same option names, is returned and shown

### S3 · Cancelled offers write nothing

- Given: the turn waiting with an offer
- When: the person cancels
- Then: the turn ends, the analysis still has one version and the turn records the answer as cancelled

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| ``01-offer-options-tool`` | M | none | The tool, the kind of wait, the event, persistence |
| ``02-answer-the-offer`` | M | `02-offer-and-wait/01-offer-options-tool` | Chosen, cancelled or words; what the Assistant receives |
| ``03-option-check`` | M | `02-offer-and-wait/01-offer-options-tool` | Each option checked before it is offered |
