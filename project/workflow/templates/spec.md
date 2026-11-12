# Ticket NN · <Ticket title>

Feature: `<slug>` · Epic: `NN-<slug>` · Size: S|M|L · Depends on: none | `<epic>/<ticket>`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/<ui|backend>/SKILL.md`
- `docs/design/modules/<module>/brief.md`, section <name>
- <existing file or folder that this ticket extends>

## Requirement

<What must exist when the ticket is done. Behaviour, not implementation. Name the use case the way the brief's action catalog names it.>

## Acceptance

Observable statements; the validator checks them from the outside.

1. <Given ... when ... then ...>
2. <...>

## Constraints

- <design rule, vocabulary, contract that must not change, port, PHI rule>
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- <what a tempted implementer might do but must not>

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
