# Epic 01 · Knowledge library

Feature: `analysis-one-shot` · Status: see `state.json`

## Goal

A person who opens the Assistant's knowledge folder understands in one minute what the Assistant knows, when each piece loads and who uses it. Skills sit in four folders by kind, the root holds an index and a README on how to contribute, every skill follows one template with the same sections, and the fourteen existing skills already follow it. The Assistant behaves as before: page guides still load for their page, task skills still load on demand, and every existing rule about its behaviour still holds.

## Why this is one testable unit

The entry point is the folder `services/assistant/.agent` and the service's own tests. A person lists the folders, opens the index and any skill, and sees the structure; they run the test suite and see it green; they start the service and send one turn on an analysis page to see the page guide still applied.

## Start

```sh
pnpm --filter @titration/assistant test
pnpm --filter @titration/assistant dev
```

Open: `services/assistant/.agent/README.md` in the worktree. Ready when: `GET http://localhost:3000/health` answers 200.

## Scenarios

### S1 · Four kinds, one index

- Given: the worktree checked out
- When: the person lists `services/assistant/.agent/skills/`
- Then: exactly the folders `pages`, `blocks`, `product` and `analysis-types` plus the file `TEMPLATE.md`; every skill folder sits inside one of the four; the index in `services/assistant/.agent/README.md` lists every skill with its kind, when it loads and who uses it, and nothing else is listed.

### S2 · Every skill follows the template

- Given: the same checkout
- When: the person opens any `SKILL.md` and the template side by side
- Then: the skill has the template's frontmatter fields and section headings in the template's order, under 150 lines, essentials in the first lines; `pnpm --filter @titration/assistant test` is green, including the test that checks the sections and the index.

### S3 · The Assistant behaves as before

- Given: the assistant service running with an API key and the MCP
- When: the person sends a turn on page `/analyses/<id>` asking "What is this page?"
- Then: the answer describes the Editor as before (the page guide loaded from its new folder), and the service log shows no error about a missing skill.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-skill-template-and-index` | S | none | `TEMPLATE.md`, the root `README.md` with contribution rules and the index, and a test that keeps the index complete |
| `02-skills-in-four-folders` | M | `01` | The fourteen skills moved under `pages`, `blocks`, `product`; `analysis-types` created; the loader reads nested folders; agents' references unchanged |
| `03-skills-rewritten-to-the-template` | M | `02` | Every skill rewritten to the template's sections; a test enforces the sections per kind; existing behaviour rules kept |
