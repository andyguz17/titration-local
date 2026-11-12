# Ticket 03 · Page head with the data line

Feature: `home-page` · Epic: `03-web-connection` · Size: S · Depends on: `03-web-connection/02-home-service-and-store`

## Read first

- `docs/modules/01-home/home-page/brief.md` ("Behaviour", page head)
- `docs/design/modules/01-home/brief.md` ("Walkthrough and why" point 1, "Layout")
- `docs/design/05-pending.md` rows 62, 65, 66
- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md` (decision 6)
- `AGENTS.md` (rules 9, 10)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/screens/home-home-lead.screen.tsx` (the page head composition)
- `apps/web/src/pages/home/` (`HomeLanding.tsx`, `greeting.ts`), `apps/web/src/stores/home.ts`, `apps/web/src/shell/entries.ts` (`href`)

## Requirement

The Home head as on H1, fed by the `home` store:

- Opening Home calls the store's `loadAll()` once.
- The greeting stays as built by `shell-frame` (pending row 62).
- The data line under it, one wrapping line with separators as on H1: today's date as "<Weekday> <day> <Month> <year>" · "Data as of <HH:mm> <today | yesterday | d Mon>, <summary>" · a "Sources" link to the `sources` entry (`/data/sources`). The summary text is the service's, shown as is.
- `tone` of the sources answer goes through the single tone map of the page (create it here: `neutral` → muted text, `warn` → `WarnText`, `danger` → `DangerText`, `ok` → `OkText`, `accent` → muted text; any unknown value → muted). This feature never receives `warn`; the map exists so later features need no change.
- Loading: an inline `Skeleton` where the data line goes, no shimmer.
- Error: "Could not load the data line." and a Retry button that calls `load("sources")` (pending row 65 copy); the greeting stays.
- Tests: ready, loading, error and retry render as described; the tone map covers every `Tone` exhaustively.

## Acceptance

1. With both servers running, Home shows the date, "Data as of 04:12 today, all four sources receiving" and a "Sources" link.
2. Choosing "Sources" opens `/data/sources`.
3. With the service stopped, the line reads "Could not load the data line." with Retry; after starting the service, Retry shows the data line without a page reload.
4. `pnpm --filter @titration/web check` and `test` exit 0.

## Constraints

- Only `@helios/ui` exports (`PageHead`, `PageHeadIdentity`, `PageHeadTitle`, `PageHeadDescription`, `PageHeadLink`, `Skeleton`, `Button`, `WarnText`, `OkText`, `DangerText`); no hex, no custom CSS beyond layout utilities; if `PageHeadDescription` cannot hold a toned text, fix it in `packages/ui` with its test.
- Never "import", "sync" or "feed" (rule 9). No Ask button (out of scope).
- The page reads the store only; it never imports `services/`.

## Out of scope

- Needs you, Pick up, Coming up (epic 04). The amber late state (pending row 67).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
