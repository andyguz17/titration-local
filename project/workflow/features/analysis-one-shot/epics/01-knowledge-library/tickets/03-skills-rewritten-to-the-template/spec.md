# Ticket 03 · Skills rewritten to the template

Feature: `analysis-one-shot` · Epic: `01-knowledge-library` · Size: M · Depends on: `01-knowledge-library/02-skills-in-four-folders`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 8, 9, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/.agent/skills/TEMPLATE.md` and `services/assistant/.agent/README.md`
- Every `SKILL.md` under `services/assistant/.agent/skills/`
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (every rule it asserts about skill content must still hold after the rewrite)
- `docs/design/modules/02-analysis/brief.md` (vocabulary and the pages the guides describe)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/brief.md` (decision 13: generic knowledge, no scripts)

## Requirement

Each of the fourteen skills is rewritten to the template: frontmatter `name`, `description`, `kind`; sections `## Use when`, `## Know`, `## Do`, `## Avoid`, `## Check` in that order (kinds `page`, `block`, `product`). Content is preserved in substance: every behaviour the current files state (date idioms for SQLite, the limit-5 test, the chart spec shape, the page descriptions, when to use which tool) lands in the right section; nothing that `agent-knowledge-files.spec.ts` asserts is lost. Essentials come first inside `## Know`. Each file stays under 150 lines; aim for the shortest file that keeps the content. `description` says in one line when to load the skill. Page guides describe what the page shows and offers (knowledge), not a sequence of clicks to perform.

A unit test (extend `agent-knowledge-files.spec.ts` or add a sibling) enforces per kind: the three frontmatter fields with `kind` among the four values, the headings in order, no heading missing, `## Pitfalls` and `## Usually matters` only for kind `analysis-type`, `## Do` absent for `analysis-type`, the 150-line cap, and the folder matching the kind (`pages/` ↔ `page`, `blocks/` ↔ `block`, `product/` ↔ `product`, `analysis-types/` ↔ `analysis-type`).

The index in `.agent/README.md` is refreshed if any description changed.

## Acceptance

1. Given the worktree, when a person opens any of the fourteen `SKILL.md`, then it has the frontmatter fields and the five headings in the template's order, and is under 150 lines.
2. Given a skill whose `kind` does not match its folder, or lacks a heading, when the unit tests run, then the new test fails naming the skill and the missing part.
3. Given the service running, when a turn asks on `/analyses/<id>` "What can I do here?", then the answer still names the Editor's blocks, Run block and the Document as before (the page guide's content survived).
4. All existing tests pass without weakening any assertion about skill content.

## Constraints

- Product vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, block, Document, Save version, Organization; never "chat".
- No skill tells the model to run a fixed sequence of tools regardless of the request; a skill states what is true and what to check.
- Skill ids unchanged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New knowledge (the TPAD skill is `04-one-shot-describe/01`; the run-before-report rules are epic 03).
- Agent files (`.agent/agents/*.md`) beyond fixing a skill reference if one breaks.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
