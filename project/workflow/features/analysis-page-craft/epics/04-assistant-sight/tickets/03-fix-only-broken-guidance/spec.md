# Ticket 03 · The Assistant fixes what is broken and never rewrites for looks

Feature: `analysis-page-craft` · Epic: `04-assistant-sight` · Size: S · Depends on: `04-assistant-sight/01-picture-in-write-result`, `03-broken-page-detection/01-measured-drawing-problems`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md` (the paragraphs on the check, `next`, warnings)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (required phrases, the 150-line limit), `page-check.ts` (`nextStepOf`)

## Requirement

The skill `analysis-page` and the `next` line of a check say what the picture and the new problems are for: an error is fixed; a warning or something seen in the picture is fixed only when it is broken (overlapping so it cannot be read, cut, empty, not drawn); a page that passed is never rewritten to look better, that is the person's to ask. The new problem kinds are named with what each means.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The skill names `nothing-drawn`, `invalid-geometry`, `zero-size`, `script-error`, `overlapping-text` and `cut-content`, and says which fail the check.
2. The skill says the picture is for finding what is broken and that looks are changed only when the person asks.
3. The `next` text of a passed check with warnings names the warnings and does not ask for a fix.
4. The skill stays within its line limit and every knowledge-file test passes.

## Constraints

- Guidance, not a script: say what the tools return and what they are for; no step-by-step choreography.
- English; vocabulary of AGENTS.md rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Creative guidance (epic 05).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
