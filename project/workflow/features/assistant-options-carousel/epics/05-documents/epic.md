# Epic 05 · The documents say what is built

Feature: `assistant-options-carousel` · Status: see `state.json`

## Goal

The briefs of the three earlier features of options, the decision record and the component library's own documents describe the options as they are now.

## Why this is one testable unit

Anyone reading the briefs finds one description of the options, the one the product has.

## Start

```sh
cd /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel
```

No server is needed. Ready when: the folder exists.

## Scenarios

Each scenario is observable from the outside. These are the steps `/manual-validation` walks the person through.

### S1 · One description

- Given: the branch of the feature
- When: you open the briefs of `assistant-options`, `assistant-more-options` and `assistant-options-non-chart`
- Then: each says the options are chosen in the conversation and points to `assistant-options-carousel` for the rules; none describes a block inside the analysis, pages, dots or the field "None of these?" as what the product does

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-briefs-and-adr` | S | `04-more-options/02-box-leaves-and-returns`, `03-full-size/01-eye-full-size` | Earlier briefs amended, pictures rendered again, the feature brief marked built |
