# Epic 01 · The standard button

Feature: `ui-standard-buttons` · Status: see `state.json`

## Goal

Every standard button of the product has 4 px corners, casts no shadow and has one of the six sizes the boards draw: text at 30, 28 or 26 px, icon squares at 32, 28 or 24 px.

## Why this is one testable unit

A person opens any page and looks at its buttons; the corner, the missing shadow and the heights are visible on the page and in Storybook, with no knowledge of the code.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py ui-standard-buttons up
```

Open: http://localhost:6074 (Storybook: http://localhost:6906). Ready when: Start shows the composer.

## Scenarios

### S1 · One corner, no shadow

- Given: the product open on Start, then on Playbooks and on the Library
- When: the person looks at every button
- Then: each has 4 px corners and is flat; the primary one (Install on a playbook) is filled with the accent and does not glow, at rest or under the pointer

### S2 · A button with a border

- Given: Playbooks open
- When: the person moves the pointer over New playbook
- Then: its 1 px border turns to the accent colour; nothing else changes shape

### S3 · One height per size

- Given: Playbooks open, then a playbook that is not installed
- When: the person compares Install under the title with Install in a row of the list
- Then: the first is 30 px high and the second 26 px; no button on the two pages has another height for the same kind

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-corner-and-shadow-tokens` | M | none | The corner tokens are 4 px and the shadow tokens are none, in the design system, the library and the web; `Button` casts no shadow |
| `02-button-sizes` | M | `01-standard-button/01-corner-and-shadow-tokens` | `Button` has the six sizes the boards draw and every use is moved to them |
