# Ticket 05 · The duration of each page check is measured and no slower than before

Feature: `analysis-page-craft` · Epic: `02-server-page-check` · Size: S · Depends on: `02-server-page-check/03-assistant-drives-renderer`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `services/assistant/src/conversation/infrastructure/telemetry-lines.ts`, `turn-observer.ts`, `jsonl-assistant-telemetry.ts`, `logger-assistant-telemetry.ts`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/baseline.md` (the orchestrator records it before ticket 03: durations of the tab's check for three questions on this stack)

## Requirement

Each page check writes one telemetry line `assistant.page_check` with the conversation id, turn id, analysis id, revision, `durationMs`, `renderMs`, `passed`, the count of problems by kind, `pictureTiles` and `pictureBytes` (0 until epic 04). `services/assistant/README.md` documents the line. The browser stays warm: a check does not launch a browser.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Every page check of a turn produces exactly one `assistant.page_check` line with those fields and no row value, title or source text.
2. On the same stack and the same three questions, the median `durationMs` is not above the median recorded in `baseline.md`.
3. Two checks in a row reuse the running browser: the second one's `renderMs` does not include a browser launch (a unit test asserts one launch for many checks).

## Constraints

- No wall-clock bound in a test (tests are deterministic); the comparison with the baseline is a validation step, not a unit test.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Optimising the model's time.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
