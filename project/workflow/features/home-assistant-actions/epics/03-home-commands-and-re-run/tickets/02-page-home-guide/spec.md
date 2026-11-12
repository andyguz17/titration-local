# Ticket 02 · The Assistant's guide for Home

Feature: `home-assistant-actions` · Epic: `03-home-commands-and-re-run` · Size: S · Depends on: `01-home-tools/02-mcp-list-attention`, `01-home-tools/03-mcp-describe-sources`

## Read first

- `docs/modules/01-home/home-assistant-actions/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/home-assistant-actions/brief.md` (decisions that replace its stale parts)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-*` (decision 1: one Plan and one `confirm_plan` before any change; decision 4: deferred tools; decision 6: `navigate`, `describe_page`)
- `services/assistant/.agent/README.md`, `services/assistant/.agent/skills/pages/page-home/SKILL.md` (the guide to extend), a sibling page guide under `.agent/skills/pages/` as the pattern
- `services/mcp/Titration/RunTools.cs` (`titration_re_run(analysisId, runId)`, `titration_get_run`), `services/titration/Titration.Infrastructure/Home/NpgsqlScheduledRunsAttentionReader.cs` (a "Run failed" row: id `attention-run-failed-{runId}`, target `analyses/{analysisId}/runs/{runId}`)

## Requirement

The Home page guide of the Assistant states the facts it needs on Home: what the page shows (Needs you, the data line, Pick up where you left off, Coming up); that `titration_list_attention` returns Needs you and `titration_describe_sources` the data line with the late sources; that a row handed over as context carries its kind, title, context, action and the path it opens; that the analysis and run of a "Run failed" row are read from that path; that a failed scheduled run is re-run with `titration_re_run` and, being a change, goes through a Plan first; that `titration_get_run` tells how a run ended; that `navigate` opens the path of a row. The two tools are reachable from a Home Conversation without the person naming them.

## Acceptance

Observable statements; the validator checks them from the outside.

1. On Home, "What needs me?" (no tool named) yields an answer with the Needs you row titles and the "data as of" line.
2. On Home, "Is the data fresh?" (no tool named) yields an answer with the last data time.
3. From a "Run failed" row, "Re-run it" yields a Plan awaiting approval; no run of that analysis is created before the approval.
4. After the approval a new run of that analysis exists.

## Constraints

- Facts and capabilities only. The guide does not say whether to stay on Home or navigate, nor fix any wording: that is the Assistant's judgement (briefing decision 2).
- Plain words; source, never feed.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Plan, source (never feed), Organization.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New tools.
- Changing the Plan mechanics.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter ./services/assistant check` and `pnpm --filter ./services/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
