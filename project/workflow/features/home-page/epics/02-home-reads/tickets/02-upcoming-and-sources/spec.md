# Ticket 02 · List upcoming and Describe sources

Feature: `home-page` · Epic: `02-home-reads` · Size: M · Depends on: `02-home-reads/01-attention-and-recent`

## Read first

- `docs/modules/01-home/home-page/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md` (sections "Decisions from the briefing", "Contract", the sample paragraph)
- `docs/decisions/0014-titration-service.md`
- `docs/design/modules/01-home/brief.md`, section "Action catalog (home)" (`describe_feeds()` is Describe sources after pending row 49)
- `docs/design/05-pending.md` rows 37, 49, 66
- `AGENTS.md` (rules 9, 11, 12)
- `.agents/skills/backend/SKILL.md`
- The handlers, readers and endpoints written by `02-home-reads/01-attention-and-recent` in `services/titration`

## Requirement

The remaining two Home reads, following exactly the pattern of ticket 01:

- Application: queries `ListUpcoming` and `DescribeSources`, interfaces `IUpcomingReader` and `ISourcesReader`.
- Infrastructure:
  - `SampleUpcomingReader`: Tests Pending at Discharge, tomorrow 06:00, note "last run ok", `neutral`; Minimum Retest Interval, tomorrow 06:30, "last run failed", `warn`; Tests Pending at Discharge, the day after tomorrow 06:00, "Shadow preview", `neutral`. All target `analyses`. Comment: replaced by Analysis schedules (and Tasks for tasks due, CDS Hooks for shadow milestones); keeps time order.
  - `SampleSourcesReader`: `lastDataAt` today 04:12 (yesterday 04:12 when the request comes earlier), `summary` "all four sources receiving", `tone` `neutral`. Comment: replaced by an adapter to the external HIE service in Infrastructure; keeps the shape; a late source turns `tone` to `warn` and names it in `summary`.
- Api: `GET /home/upcoming` → `{ items: UpcomingItem[] }`, `GET /home/sources` → `SourcesSummary`, fields as in the feature brief's contract.
- Logs and tests as in ticket 01.

## Acceptance

1. `GET /home/upcoming` answers 200 with three items in time order, notes "last run ok", "last run failed", "Shadow preview", tones `neutral`, `warn`, `neutral`, each with `id`, `at`, `title`, `note`, `tone`, `target`.
2. `GET /home/sources` answers 200 with `lastDataAt` at 04:12 local time, `summary` "all four sources receiving", `tone` `neutral`.
3. `pnpm --filter @titration/titration check` and `test` exit 0.

## Constraints

- Same layering, naming, serialization and no-colour rules as ticket 01.
- Never the words "import", "sync" or "feed" in sample text (rule 9, pending row 49).

## Out of scope

- A real HIE adapter. Late sources. OpenAPI (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
