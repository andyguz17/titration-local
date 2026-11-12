# Ticket 02 · The Assistant's rule for a view that is not available

Feature: `hfs-upgrade-and-view-failures` · Epic: `04-assistant-view-not-available` · Size: M · Depends on: `04-assistant-view-not-available/01-mcp-view-tools`

## Read first

- `AGENTS.md` (rules 2, 9, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade-and-view-failures/brief.md` (decision 5, the owner's words)
- `services/assistant/.agent/agents/assistant.md` (142 lines; the limit is 150): the lines that mention views (34, 44, 59, 68, 73, 105, 114-117) and "The data source is not answering." (line 101)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (exact-substring assertions at 148-152, 233, 304, 491-498; the 150-line limit at 83)
- `services/assistant/src/conversation/infrastructure/data-profile-first.ts` and its spec (the gate that requires the data profile before a Plan)
- `services/assistant/src/conversation/plan.spec.ts` (lines 120, 128)

## Requirement

The Assistant's instructions gain one rule, in the place where they say how to read the views before answering or planning, with exactly these sentences:

```
A view listed with `available` false, or profiled with a `problem`, cannot be read right now. Never query it, never plan a step that reads it, and never state or estimate its rows or values. Say in plain words that the view is not available right now. When another available view really answers the question, offer it and say what changes; when none does, say so and stop there.
```

Where the instructions list the views for the person (creating an analysis "from the data"), a view that is not available is named as not available and is never passed to `titration_create_analysis_from_data`.

The data-profile gate keeps working: a profile answer that holds a view with a `problem` counts as the profile having been read; it neither blocks the Plan nor is treated as a failure of the data source. "The data source is not answering right now" stays reserved for the cases its rule names today.

The file stays within its 150-line limit: the rule is one bullet, and nothing else is reworded.

## Acceptance

1. `services/assistant/.agent/agents/assistant.md` holds the four sentences above, exactly, once.
2. The knowledge-files spec pins those sentences with the same exact-substring style it uses for the other rules, and the line limit test passes.
3. The data-profile gate's spec covers a profile answer with one view carrying a `problem`: the gate lets the Plan through.
4. In a Conversation on the running stack with one view not available: asked which views there are, the Assistant names it as not available; asked for its rows, it states no number and does not call the view empty or missing; asked to use it where another view answers the question, it offers or uses that other view and says so.

## Constraints

- Vocabulary: Assistant, Conversation, Plan, Organization (rule 9). Plain words; the rule shows no SQL, code or error text to the person.
- No new tool, no change to tool selection, no change to the Plan card or to `plan_step` lines other than what the rule implies.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The block author and reader subagents' files, unless a spec that pins them fails; then state it in the report and change only what the failing assertion needs.
- The copy "The data source is not answering right now".

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green (use the workspace name its `package.json` declares).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
