# Ticket 02 · The Assistant writes the name and details unprompted and keeps them in line

Feature: `assistant-question-box` · Epic: `04-playbook-name-and-details` · Size: M · Depends on: `04-playbook-name-and-details/01-name-origin-and-assumptions-stored`

## Read first

- `docs/modules/12-playbooks/playbook-auto-name-and-details/brief.md` ("Behaviour", S1, S4, S5, S6), read with `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md` decisions 5, 6, 7, L10, which override it
- `AGENTS.md` (rules 1, 2, 9, 13, 20, 21)
- `services/assistant/.agent/README.md` (rules for knowledge files: Markdown only, under 150 lines, essentials first, no prompt text in TypeScript)
- `services/assistant/.agent/skills/product/playbook-studio/SKILL.md` (today the Guide is drafted "when the expert asks for it")
- `services/assistant/.agent/agents/assistant.md`
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`, `turn-system-prompt.spec.ts`
- `services/mcp/Titration/PlaybookDraftTools.cs` (the descriptions of `titration_write_playbook_about` and the Guide tools)

## Requirement

Give the Assistant the guideline, in its knowledge files and tool descriptions, that a playbook describes itself without the person asking:

- In the turn that starts a playbook's first analysis, it also names the playbook and writes what it is for, the questions it answers and the Guide, from what was built.
- When later work changes what the playbook does, it brings those in line in the same turn.
- A name a person gave is the person's: the turn context says who named it (ticket 01), and the tool refuses the change.
- A choice only a person can make, which it made to keep going, is written in the Guide as an assumption, never as a rule the person gave. It does not stop to ask about such a choice while the person works; what is still assumed is asked at Publish (epic 05).
- When asked what the Guide says, it can say which points are its own assumptions.

The guideline states purpose and the outcomes. It fixes no wording, no order of sentences and no list of triggers (AGENTS.md rule 21). Remove the instructions this replaces (the Guide drafted only on request, sections that wait for the expert); never tell the Assistant what used to exist or what it cannot do.

## Acceptance

1. Given New playbook and one first message, when the turn ends, then the playbook has a name, a purpose, at least one question it answers and a Guide file with text, with no further message.
2. Given a playbook whose name a person gave, when the person asks for more analyses, then the name is unchanged and the purpose or the questions are still written by the Assistant.
3. Given a playbook with two analyses and a third added on a new subject, when the turn ends, then the questions it answers were written again in that turn (the draft's change list shows it).
4. The knowledge-file tests pass with the changed skill: frontmatter, length, index, and no assertion on the Assistant's prose.

## Constraints

- All of it is Markdown under `services/assistant/.agent/` plus tool descriptions; no prompt text in TypeScript.
- Tests depend on structure only: which tool was called, that a field is present. Never the words of a name, a purpose or a Guide.
- No scripted question, no per-scenario instruction, no mention of the Details view's layout.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- What starts the turn after Save as playbook (ticket 04) and the Publish turn (epic 05).
- Any web change.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green; `pnpm --filter @titration/mcp test` when a tool description changed.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
