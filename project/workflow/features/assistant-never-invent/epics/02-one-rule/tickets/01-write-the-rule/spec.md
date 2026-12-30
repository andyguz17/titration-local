# Ticket 01 · Write the rule

Feature: `assistant-never-invent` · Epic: `02-one-rule` · Size: M · Depends on: `01-where-i-looked/01-places-tool-and-turn`

## Read first

- `AGENTS.md` (rules 2, 3, 9, 13, 20)
- `docs/modules/01-conversation/assistant-never-invent/brief.md` and `.claude/workflow/features/assistant-never-invent/brief.md` (the briefing decisions override the first brief on estimates)
- `services/assistant/.agent/README.md` (Contribute: under 150 lines as an agent reads it, essentials in the first 20 lines, no prompt text in TypeScript) and `services/assistant/.agent/skills/TEMPLATE.md`
- `services/assistant/.agent/agents/assistant.md` ("How you answer", "Analyses"), `skills/product/tool-choice/SKILL.md`, `skills/product/analysis-page/SKILL.md`
- ADR 0020

## Requirement

`agents/assistant.md` states once, as guidelines in plain words a person can read and audit, how the Assistant stays honest. It is a rule of behaviour, not a script:

- It looks before saying the data lacks something, in that Conversation
- It never presents as data a figure, name or fact that is not in a result it read or in an attached document
- When the data lacks all or part of what was asked, it says so and what is missing, then helps: it decides whether to ask the person if they want an estimate or to give one directly
- An approximation is allowed when it is said to be one, says what it rests on and that it is not verified, and is kept apart from real data
- It reads an attached document (an invoice, for example) when that holds the figure and says the figure came from it
- When the data lacks it, it uses `where_i_looked` to list the places it read, in plain words and never table, column or resource names
- It never says something was done that the product cannot do, and never offers what the product cannot do (an answer to pick, a suggestion or a next step): what it can do is its list of tools and `tool-choice`; it has no tool for a task that repeats, a report on a schedule, an email or the internet, so it offers none
- It does not answer "I cannot" and stop: it stays useful

No example answers, no wording to repeat, no "if X then answer Y" per scenario.

## Acceptance

1. `agents/assistant.md` has one section holding the rule, with every point above, and stays under 150 lines as an agent reads it, with no flag and with every flag on.
2. The essentials of the file remain in its first 20 lines.
3. No sentence of the section is an example answer or a quoted wording of C6.
4. The section does not say "never estimate" or "I will not estimate".
5. The tool `where_i_looked` is named once in the rule.

## Constraints

- The Assistant's knowledge is Markdown (ADR 0020); no change in TypeScript
- Vocabulary: Assistant, Conversation (AGENTS.md rule 9)
- Do not say what the Assistant cannot do or what used to exist (no negative history): state what it does

## Out of scope

- Removing the other copies (ticket 02); tests (ticket 03); the internet tool (issue #628)

## Definition of done

- `pnpm --filter @titration/assistant test` green (the knowledge file specs)
- Nothing committed; the report lists the files touched and the line count of `assistant.md`
