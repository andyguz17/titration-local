# Ticket 03 · The block author tries before returning

Feature: `assistant-reliability` · Epic: `03-try-block` · Size: M · Depends on: `03-try-block/02-try-tool-in-mcp`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 11, 12, 13, 15)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `services/assistant/README.md`, section "Agents" (frontmatter `tools`, `discover`)
- `services/assistant/.agent/agents/block-author.md`, `.agent/README.md`
- `services/assistant/src/conversation/tools/block-run-count.ts` (+ spec) and `src/conversation/block-run-limit.ts` (the pattern for counting and refusing)
- `services/assistant/src/conversation/infrastructure/delegate-tool.ts` (+ spec): how a delegate task runs its own agent, where a per-task state can live
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`

## Requirement

The block author tests every block before it returns, and cannot loop.

Instructions (`block-author.md`): `titration_try_block` joins its tools. The sentence "Python and chart code cannot be run by you" is gone. The author tries every block it writes or fixes, of any type, with the analysis id and the position it will take, reads the outcome, fixes and tries again until the try is ok, and returns only code whose try was ok; when it cannot within its tries, it says so in the closing sentence and returns the best code with what still fails. For a chart or a compute with inputs it tries after the earlier blocks ran; when the try answers that no run exists yet, it says that the block waits for the earlier blocks' run and returns the code checked against `read_analysis`. The skill `analysis-sql`'s "Check" keeps `hfs_run_sql` with a small limit as the first test of a SELECT and names the try as the test of the whole block.

Service: one block-author task gets at most five calls of `titration_try_block`; the sixth is refused before the MCP is called, with the sentence `You have tried five times in this task: return the best code and say what still fails`. The count is per delegate task (a fix task starts at zero) and lives where the delegate's agent state lives. Each refusal logs an `assistant.tool_call` line with `outcome` `refused`; never code.

The `escalate` run (the author on the stronger model) gets its own five.

## Acceptance

1. Given `block-author.md`, then `titration_try_block` is in its `tools`, the "cannot be run by you" sentence is gone, and a sentence says only code whose try was ok is returned.
2. Given a delegate task of the block author in which `titration_try_block` was called five times, when it is called a sixth time, then the call fails with the sentence above and no MCP call is made.
3. Given a new delegate task, then the count starts at zero.
4. Given `analysis-sql/SKILL.md`, then its "Check" names the try as the test of the block.
5. Given `pnpm --filter @titration/assistant test`, then tests cover 1 to 4 and the suite is green.

## Constraints

- English, product vocabulary, files under 150 lines.
- No prompt text in TypeScript; the refusal is the tool's error sentence, as the run refusal is.
- Nothing is shown to the person for a try: no `plan.step`, no action line, no sources (decision 3 of the brief).

## Out of scope

- The orchestrator's instructions beyond naming that the author tests before returning (epic 05 rewrites them).
- Any page change.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
