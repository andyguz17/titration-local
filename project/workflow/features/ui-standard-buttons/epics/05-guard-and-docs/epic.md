# Epic 05 · Kept and written down

Feature: `ui-standard-buttons` · Status: see `state.json`

## Goal

Storybook shows the one button and the geometry of the standard, a test of the library fails when a control gets a corner or a shadow of its own, and the documents an agent reads say the standard.

## Why this is one testable unit

A person opens Storybook and sees the standard; a person runs one test command and reads three documents. No code knowledge is needed to tell pass from fail.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py ui-standard-buttons up
```

Open: http://localhost:6074 (Storybook: http://localhost:6906). Ready when: Start shows the composer.

## Scenarios

### S1 · Storybook

- Given: Storybook open on Components, Button
- When: the person looks at the stories
- Then: one Button with 4 px corners and no shadow, three text heights and three icon squares; no story named after a removed size

### S2 · Geometry

- Given: Storybook open on the geometry page of the foundations
- When: the person reads the corners and the shadows
- Then: the corners of a button, an input, a small control and a pill read 4 px; the shadows read none

### S3 · P1, A14 and R2 beside the product

- Given: the three reference pictures of the feature brief and the product on Playbooks, on an analysis and on a report
- When: the person compares the buttons
- Then: they match in shape, height, fill and border

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-stories-and-geometry` | S | `01-standard-button/02-button-sizes` | The Button and IconButton stories and the geometry page show the standard |
| `02-standard-guard-test` | S | epics 02, 03 and 04 | A test of the library keeps hand-set corners and shadows out |
| `03-docs-say-the-standard` | S | `01-standard-button/02-button-sizes` | The `ui` skill, the library README, the pending rows and the feature brief say the standard |
