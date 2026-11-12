# Ticket 01 · Analysis-type skills removed

Feature: `assistant-reliability` · Epic: `05-skills-as-guidance` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 3, 4, 8, 13, 15)
- `services/assistant/.agent/README.md` (folder table, contribution rules, index), `.agent/skills/TEMPLATE.md`, `.agent/skills/analysis-types/README.md`
- `services/assistant/README.md`, the sentences naming `analysis-types/` (configuration table, "Agents", "Layout")
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (`SKILL_FOLDERS`, the TPAD tests, the analysis-type orchestrator test), `knowledge-index.spec.ts`, `skill-library.ts`
- `services/assistant/.agent/agents/assistant.md`, section "Analysis-type skills"
- `docs/design/05-pending.md`, row 148 and the rows 158 to 161 added by this feature
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`

## Requirement

The analysis-type kind leaves the Assistant's knowledge.

- `services/assistant/.agent/skills/analysis-types/` is deleted, the TPAD skill and the folder README with it.
- `TEMPLATE.md`: the `kind` values are `page`, `block` and `product`; the "Usually matters" section and every mention of an analysis type are gone.
- `.agent/README.md`: the folder table has three skill folders; the contribution rule about analysis types is gone; the index has no row for the TPAD skill.
- `services/assistant/README.md`: the three sentences that list four folders list three.
- `assistant.md`: the section "Analysis-type skills" is deleted; nothing else of the file changes in this ticket.
- Tests: `SKILL_FOLDERS` has three entries; the tests that read the TPAD skill and the one that teaches the orchestrator to load an analysis-type skill are removed; a test asserts that no folder named `analysis-types` exists and that no file under `.agent` contains `analysis-type`.
- Docs: `docs/design/05-pending.md` row 148 already reads `superseded by 161` (set with the pending rows of this feature); keep it. ADR 0020 gets a dated line saying analysis-type skills were retired on 2026-11-03 and why (knowledge of a kind of analysis is not the Assistant's to memorise; it explores the data).

## Acceptance

1. Given the worktree, then `services/assistant/.agent/skills/analysis-types` does not exist and `grep -r "analysis-type" services/assistant/.agent` matches nothing.
2. Given `TEMPLATE.md`, then its `kind` line lists `page | block | product`.
3. Given `.agent/README.md` and `services/assistant/README.md`, then neither names `analysis-types`.
4. Given `assistant.md`, then it has no "Analysis-type skills" heading.
5. Given row 148 of `05-pending.md`, then its status reads `superseded by 161`; given ADR 0020, then a dated 2026-11-03 line records the retirement.
6. Given `pnpm --filter @titration/assistant test`, then it is green and includes the test of 1.

## Constraints

- Only removals and the index, README, test and docs updates named here; no rewriting of other sentences (ticket 02 and 03 do that).
- English; the ADR line follows the file's dated-note style.

## Out of scope

- Removing TPAD examples from `assistant.md`, the block skills, `page-home` and `titration-overview` (tickets 02 and 03).
- The seeded sample analyses and migrations (data, not knowledge).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
