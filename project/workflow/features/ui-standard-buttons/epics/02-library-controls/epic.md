# Epic 02 · The controls of the library

Feature: `ui-standard-buttons` · Status: see `state.json`

## Goal

The composer, the controls of a conversation, the frame of the application and the header of an analysis follow the standard: 4 px corners, no shadow, the sizes the boards draw. Only the avatar is round.

## Why this is one testable unit

A person walks Start, a conversation and an analysis and sees no pill, no circle but the avatar and no shadow under a control.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py ui-standard-buttons up
```

Open: http://localhost:6074 (Storybook: http://localhost:6906). Ready when: Start shows the composer.

## Scenarios

### S1 · The composer

- Given: Start open
- When: the person looks at the composer, Attach and Send
- Then: the composer has 4 px corners and no shadow; Send is a 34 px square filled with the accent; Attach is 30 px high with a hairline border

### S2 · The frame

- Given: the menu open, then folded to the rail
- When: the person looks at New conversation, the items of the menu, the buttons of the rail and the theme toggle
- Then: each has 4 px corners; New conversation and the selected item cast no shadow; the theme toggle is not a circle; the avatar is round

### S3 · Icon buttons are squares

- Given: an analysis open on the right
- When: the person looks at Export PDF, More and Close in its header
- Then: each is a 32 px square with 4 px corners and a hairline border

### S4 · Suggestions and questions

- Given: Start open, then an answer with suggestions under it
- When: the person looks at the questions of a playbook on Start and at the suggestions
- Then: each has 4 px corners; none is a pill

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-composer` | S | `01-standard-button/02-button-sizes` | Composer, Send (34 px square), Stop, Attach and the choices |
| `02-conversation-controls` | M | `01-standard-button/02-button-sizes` | Suggestions, questions of a playbook, the slash menu's rows, tags and chips, fields, checkbox |
| `03-frame-controls` | M | `01-standard-button/02-button-sizes` | Menu, rail, top bar, theme toggle, segmented control, mode switch; the avatar stays round |
| `04-artifact-and-report-controls` | M | `01-standard-button/02-button-sizes` | The header of an artifact, the version control, the strips and tabs of an analysis and a report |
