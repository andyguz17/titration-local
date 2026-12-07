# Epic 02 · The door that saves a view

Feature: `views-made-by-the-assistant` · Status: see `state.json`

## Goal

One command in titration saves a view in the Organization's HFS. The view is marked as made by the Assistant, never replaces another, exists only for a resource type that has data, and is listed, accepted by the code check and profiled right away. The Assistant has one tool that calls it.

## Why this is one testable unit

A person sends one ViewDefinition to titration with `curl` and sees it in the list of views a moment later; sending it again is refused.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py views-made-by-the-assistant up
```

Open: http://localhost:5374. Ready when: the Shell shows. Load the sample without views as the first precondition of any validation file of this epic says.

## Scenarios

### S1 · Save a view and use it at once

- Given: the slot's HFS holds the sample; no view is named `manual_specimens`
- When: the request of step 1 of `tickets/01-create-view/validation.md` is sent with the name `manual_specimens`, then `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views`
- Then: the first answers 201; the list shows `manual_specimens` with its two columns; within a minute `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views/profile` has it too

### S2 · A name already in use is refused

- Given: S1 was done
- When: the same request is sent again
- Then: 422 with the problem `name-taken`; the view in HFS is unchanged

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-create-view` | L | `01-data-shape/01-resource-counts` | The command that saves a ViewDefinition in HFS, with its rules |
| `02-usable-at-once` | M | `01-create-view` | The kept list of views is forgotten and the new view is profiled |
| `03-create-view-tool` | S | `02-usable-at-once` | The Assistant's tool that calls the command |
