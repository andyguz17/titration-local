# Epic 01 · The rows of Steps read as the board draws them

Feature: `study-steps-kind-colour` · Status: see `state.json`

## Goal

On the page of one question in Study, a person ties each row of Steps to its bar by colour, spots a failed step at once and sees which row is picked.

## Why this is one testable unit

It is one list on one page. Anyone can open it and compare the squares with the bars and the legend above.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py study-steps-kind-colour up
sh /home/andres/Helios/titration/.claude/workflow/features/study-steps-kind-colour/epics/01-steps-rows-as-drawn/tickets/01-colour-of-each-step/seed.sh
```

Open: http://localhost:5274/study/steps-colour-check/q1. Ready when: the page shows "Which service ordered the most tests?" and six steps.

## Scenarios

### S1 · Each row wears the colour of its bar

- Given: the page of the seeded question
- When: the person looks at Steps and at the legend of the lanes
- Then: every row has a small square between its number and its name, in the colour the legend gives to its kind; steps 2 and 3, which failed, have the rose square of "A step that failed" and the word "failed" in red, semibold

### S2 · The picked row stands out

- Given: the same page, which opens on step 2
- When: the person clicks another row, or a bar
- Then: that row, and only that one, has a light blue ground and its name in bold

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-colour-of-each-step` | S | none | The square, the failed time and the picked row, from one source of colour |
