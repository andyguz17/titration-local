# Ticket 02 · The record keeps a moment for each thing done with a view or a calculation

Feature: `study-resources` · Epic: `02-record-resources` · Size: L · Depends on: `02-record-resources/01-tools-say-what-they-did`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`, sections "Study record" and "Study"
- `docs/decisions/0052-*.md`
- `services/assistant/src/conversation/infrastructure/turn-observer.ts`, `services/assistant/src/telemetry/study-requests.ts`, `services/assistant/src/conversation/infrastructure/postgres-study-record.ts`
- `services/assistant/migrations/0034` to `0036` (the Study tables)
- `services/assistant/src/conversation/infrastructure/titration-option-calculations.ts` and `page-check.ts` (runs that are not tool calls)

## Requirement

When the record keeps a tool call it also keeps the moments of that call (see "Moments" in the Contract): one row per thing touched, with the Organization, the Conversation, the question, the step, the kind (`view`, `sql-view`, `calculation`, `sql-query`), the name, the verb (`looked`, `made`, `read`, `used`, `changed`, `deleted`, `failed`), the seconds of the call, a short note (rows, columns, the error), whether the thing was already there before this Conversation and where it came from, and what it is at that moment (the ViewDefinition, the SQL or the Python) when the call carried it. The table of which tool gives which moment is in the Contract; it includes the tools retired on 2026-12-21 that records up to 90 days old may hold only for reading old rows (nothing is rebuilt). Runs of calculations made for the box of options and for the check of a page are recorded as moments too. A thing is already there when the record of this Conversation has no earlier `made` for it. A refused write (`written: false`) and a failed run are `failed`, not `made` or `used`. Moments follow the retention of the record and stay when the person deletes the Conversation.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After the precondition, the database of the Assistant has moments for the Conversation: `made` for the view `study_check_moments`, `made` and `used` for a calculation, and `used` or `read` for a view that was already there.
2. A tool call that fails on a missing column gives a `failed` moment for the view its SQL names.
3. Writing a moment never fails the question: a moment that cannot be written is dropped and logged, as tool calls are today.

## Constraints

- A migration adds the table; names start with the Organization as ADR 0011 says.
- No model call. No read of HFS from the Assistant to learn an origin: it comes from the tool answers of ticket 01.
- No backfill of earlier records (everything stored is wiped on deploy).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reading the moments (epic 03).
- Insights (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/assistant test`; database specs with `ASSISTANT_TEST_DATABASE_URL`).
- `pnpm --filter @titration/assistant check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
