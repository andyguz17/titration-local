# Ticket 02 · Pick up and Coming up

Feature: `home-page` · Epic: `04-home-sections` · Size: M · Depends on: `03-web-connection/02-home-service-and-store`

## Read first

- `docs/modules/01-home/home-page/brief.md` ("Behaviour", Pick up and Coming up)
- `docs/design/modules/01-home/brief.md` ("Walkthrough and why" points 3, 4 and 5, "Layout")
- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md` (decisions 5 and 6, "Contract")
- `docs/design/05-pending.md` rows 64 and 67
- `AGENTS.md` (rules 9, 10)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/screens/home-home-lead.screen.tsx` (the `MarginAside` composition)
- `apps/web/src/pages/home/` (the tone map and the age formatter of ticket 01 if present), `apps/web/src/stores/home.ts`, `apps/web/src/shell/entries.ts`

## Requirement

The sticky margin of H1, from the `recent` and `upcoming` sections of the store:

- "Pick up where you left off": one row per recent item in the order received, `title`, `detail`, the age of `at` (the page's shared age formatter), a `LifecycleBadge` of `lifecycle`, or, when `lifecycle` is null, a muted badge with `typeLabel`; an `AgentMark` when `byAssistant` is true. Choosing the row opens `href(target.entry)`.
- "Coming up": one `UpcomingEntry` per item, the time of `at` as "<Wkd> <d> <Mon> <HH:mm>" (for example "Tue 21 Oct 06:00"), `title`, and `note` weighted by `tone` (`neutral`, `accent`, `ok` → default, `warn` → warning, `danger` → destructive, unknown → default). No "Schedules" link (pending row 64).
- If the age formatter and the tone map do not exist yet (ticket 01 not run), create them in the page folder for both tickets to share.
- Nothing is keyed on a sample value.
- Tests: badge or type label per item, the Assistant mark, navigation, the time format, note weights by tone.

## Acceptance

1. With both servers running, Pick up shows Tests Pending at Discharge (Published, "3 h"), Q3 2026 Executive Briefing (In review, Assistant mark, "4 h"), Physician Benchmarking (Draft, "yesterday"), run_01JA7Q… (Run).
2. Coming up shows three entries in time order with "last run ok", "last run failed" in warning weight, "Shadow preview"; no "Schedules" link.
3. Choosing Q3 2026 Executive Briefing opens `/reports`; choosing Tests Pending at Discharge opens `/analyses`.
4. The margin stays in view while the page scrolls, as on H1.
5. `pnpm --filter @titration/web check` and `test` exit 0.

## Constraints

- Only `@helios/ui` exports (`MarginAside`, `Section*`, `ListRow*`, `LifecycleBadge`, `Badge`, `AgentMark`, `UpcomingEntry*`); no hex, no raw interactive elements. A gap is fixed in `packages/ui`.
- No "N tasks for you", no tasks due (pending row 67).
- The page reads the store only.

## Out of scope

- Needs you (ticket 01). Loading and error rendering (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
