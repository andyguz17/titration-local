# Ticket 03 · Structure checks

Feature: `assistant-never-invent` · Epic: `02-one-rule` · Size: S · Depends on: `02-one-rule/02-point-the-copies`

## Read first

- `AGENTS.md` (rules 13, 20)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`, `prompt-flag-files.spec.ts`, `system-prompt.spec.ts`, `turn-system-prompt.spec.ts`
- `services/assistant/.agent/README.md` (Contribute)
- `docs/modules/01-conversation/assistant-never-invent/brief.md` ("What is not checked today")

## Requirement

Tests of structure for what the rule relies on, nothing about wording:

- `agents/assistant.md` is loaded and sent to the model with the rule's section present (checked by the section heading, not by its sentences)
- The tool `where_i_looked` is in the tool list of `assistant.md` and in `tool-choice`
- Every agent and skill file stays under 150 lines as read with no flag and with every flag on (extend the existing check only if it does not already cover it)

## Acceptance

1. Removing the rule's section heading makes a test fail.
2. Removing `where_i_looked` from the tool list makes a test fail.
3. No test reads, compares or matches an answer of the Assistant or a sentence of the rule.

## Constraints

- Extend existing specs; do not add a CI job
- No test of wording, no model call, no judge

## Out of scope

- Any check of how the Assistant answers

## Definition of done

- `pnpm --filter @titration/assistant check` and `test` green
- Nothing committed; the report lists the files touched
