# Ticket 01 · Skill template and index

Feature: `analysis-one-shot` · Epic: `01-knowledge-library` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 6, 8, 9, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (knowledge in files, stable ids)
- `services/assistant/README.md`, section Agents
- `services/assistant/.agent/agents/*.md` and `services/assistant/.agent/skills/*/SKILL.md` (the fourteen skills as they are)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (the 150-line cap and the rules it asserts)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/brief.md` (decisions 2 and 13)

## Requirement

Two files in the Assistant's knowledge root and one test:

1. `services/assistant/.agent/skills/TEMPLATE.md`: the template every skill follows. It is a plain file, not a skill folder, so the loader ignores it. Frontmatter fields: `name` (the stable id, equal to the folder name), `description` (one line that says when to load it; the orchestrator and the skills plugin read it to choose), `kind` (`page`, `block`, `product` or `analysis-type`). Body sections, in this order, with these exact headings:
   - `## Use when` (one to three lines)
   - `## Know` (the essentials, first; facts, names, limits)
   - `## Do` for kinds `page`, `block`, `product`; replaced by `## Usually matters` for kind `analysis-type` (what the analysis is about, grain and denominators, data that usually intervenes, measures that make sense; never steps, never a block list)
   - `## Avoid`
   - `## Check` (how the agent verifies its own result before delivering)
   - `## Pitfalls` only for kind `analysis-type`
   The template carries one-line guidance under each heading and a note at the top: under 150 lines, English, product vocabulary (AGENTS.md rule 9), essentials in the first 20 lines, no procedure that a button or a page would follow blindly; an `analysis-type` skill informs and never prescribes.
2. `services/assistant/.agent/README.md`: how to contribute (the four folders and what belongs in each; copy `TEMPLATE.md`; the cap; the tests that guard the files; English and vocabulary; an `analysis-type` skill describes what usually matters, never a procedure; the orchestrator stays generic) and the **index**: one table with every skill: name, kind, folder, when it loads (by page kind, on demand by the orchestrator, carried by which agent), used by (agent names). It also lists the four agents with model and purpose, in one table. It links to ADR 0020 and is linked from the Agents section of `services/assistant/README.md`.
3. A unit test next to `agent-knowledge-files.spec.ts` that reads the index and the skills folder and fails when a skill folder is missing from the index or the index names a skill that does not exist. Until ticket 02 moves the folders, the index lists the fourteen skills with their future folder and the test accepts both the flat and the nested layout (ticket 02 removes the flat case).

## Acceptance

1. Given the worktree, when a person opens `services/assistant/.agent/skills/TEMPLATE.md`, then it has the frontmatter fields and the headings above, in order, with the note on `analysis-type` skills.
2. Given the worktree, when a person opens `services/assistant/.agent/README.md`, then the index names all fourteen skills (`analysis-chart`, `analysis-commentary`, `analysis-compute`, `analysis-sql`, `tool-choice`, `titration-overview`, `page-home`, `page-analyses`, `page-analysis-editor`, `page-analysis-data`, `page-analysis-document`, `page-analysis-runs`, `page-analysis-history`, `page-analysis-publish`) with kind, folder, when it loads and used by, and the four agents.
3. Given a skill folder renamed or added without touching the index, when `pnpm --filter @titration/assistant test` runs, then the new test fails naming the skill.
4. `services/assistant/README.md` Agents section links to `.agent/README.md`.

## Constraints

- English, product vocabulary: Assistant, Conversation, Plan, block, Document, Organization; never "chat", never "template" for a skill file in the sense of an analysis template (call it "the skill template").
- The template is guidance for a model as much as for a person: short lines, concrete headings, no prose paragraphs.
- Nothing in the knowledge files or the README names any person, hospital or customer other than the fictional Northgate Health.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Moving skills (ticket 02) or rewriting their content (ticket 03).
- Any change to the loader or to agents.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
