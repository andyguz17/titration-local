# Ticket 05 · Sources line

Feature: `assistant-connection` · Epic: `02-web-connection` · Size: S · Depends on: `02-web-connection/04-thought-stopped-failed`

## Read first

- `docs/design/modules/00-shell/brief.md` ("Patterns fixed here for every module": every data answer carries its sources; Walkthrough point 4)
- `docs/design/05-pending.md` row 38 (the decided words: "de-identified sample", "the run of Oct 6 · data as of 2026-10-06 04:12", "live data")
- Artboard `docs/design/mockups/shell/Assistant-Answered.dc.html` (second turn: `De-identified sample · data as of 2026-10-06 04:12`)
- `docs/decisions/0015-assistant-contract.md` (Events `sources`, Turn `sources`)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-connection/brief.md` (decision 3)
- `AGENTS.md` (rules 9, 10)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (`AssistantSources`), `packages/ui/src/components/source-line/source-line.tsx`
- `apps/web/src/shell/AssistantAnswerView.tsx` (how the sources line is rendered since `assistant-panel`)

## Requirement

The sources line is shown exactly when the service sent one, with the decided words.

- `AssistantAnswerView` renders `AssistantSources` only when the turn's `sources` is not null. The line reads, parts separated by ` · ` and omitted when absent: `From <run>` (the run id as a link-styled item, as `assistant-panel` renders it), the `dataMode` with its first letter capitalised when it starts the line (`De-identified sample`, otherwise `de-identified sample`), `data as of <dataAsOf>` with the ISO timestamp formatted `YYYY-MM-DD HH:mm` in the browser's local time.
- A turn with `sources` null, including every turn in this feature until a tool returns data, has no sources line and no placeholder.
- The `assistant-panel` sample or default that filled `sources` from anything but the service is removed if one exists.

## Acceptance

1. Dock tests: `sources` `{dataMode: "de-identified sample", dataAsOf: "2026-10-06T04:12:00Z"}` renders `De-identified sample · data as of 2026-10-06 04:12` (test with the timezone fixed to UTC); with `run` `"run_01JA7Q"` the line starts `From run_01JA7Q · de-identified sample`; `sources` null renders no element with the sources role or class.
2. `pnpm --filter @titration/web check` and `test` green.

## Constraints

- Never fill in a missing part (decision 3); never "import" or "sync" (row 38).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The service sending sources for any real tool; the user-menu data-mode line.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
