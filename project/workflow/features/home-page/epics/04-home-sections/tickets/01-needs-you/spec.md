# Ticket 01 · Needs you

Feature: `home-page` · Epic: `04-home-sections` · Size: M · Depends on: `03-web-connection/02-home-service-and-store`

## Read first

- `docs/modules/01-home/home-page/brief.md` ("Behaviour", Needs you; "Components from `@helios/ui`")
- `docs/design/modules/01-home/brief.md` ("Walkthrough and why" points 2 and 5, "Layout")
- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md` (decisions 5 and 6, "Contract")
- `docs/design/05-pending.md` row 67
- `AGENTS.md` (rules 9, 10)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/screens/home-home-lead.screen.tsx` (the Needs you composition and the `MarginLayout`)
- `apps/web/src/pages/home/`, `apps/web/src/stores/home.ts`, `apps/web/src/shell/entries.ts` (`href`), the tone map written by `03-web-connection/03-page-head` (if that ticket has not run yet, create the map here and the page head reuses it)

## Requirement

Needs you in the wide column of `MarginLayout`, drawn from the `attention` section of the store, exactly as H1 composes it:

- Section title "Needs you", `SectionCount` with the number of items, a rule.
- One `AttentionRow` per item, in the order received: kind chip with `kindLabel` in the badge variant of its `tone` (the single tone map: `neutral` → muted, `accent` → accent, `ok` → ok, `warn` → warning, `danger` → danger, unknown → muted), `title`, `context`, the age of `at`, and one `Button` labelled `actionLabel` that navigates to `href(target.entry)`.
- Age of a time, one shared formatter for the page: under 60 minutes "N min", under 24 hours "N h", under 48 hours "yesterday", otherwise "N d".
- Nothing is keyed on a kind, a title or any other sample value: a new item kind renders with no code change.
- Tests: rows render the fields of a given answer; the button navigates to the entry of `target`; an unknown tone renders as muted; the age formatter's four bands.

## Acceptance

1. With both servers running, Needs you shows the count 4 and four rows in the order Needs review, Changes requested, Run failed, Broken reference, with the buttons Review, Open comment, Open run, Fix and the ages "2 h", "5 h", "6 h", "yesterday".
2. "Review" and "Open run" open `/analyses`; "Open comment" and "Fix" open `/reports`.
3. The layout matches H1 at 1440 × 900 (wide column, margin to the right).
4. `pnpm --filter @titration/web check` and `test` exit 0.

## Constraints

- Only `@helios/ui` exports (`MarginLayout`, `Section`, `SectionHeader`, `SectionTitle`, `SectionCount`, `SectionContent`, `AttentionRow*`, `Badge`, `Button`); no hex, no raw interactive elements, no custom CSS beyond layout utilities. A gap is fixed in `packages/ui` with its test.
- No Ask icon, no "N more", no quiet sentence, no row removal (out of scope, pending row 67).
- The page reads the store only.

## Out of scope

- The margin (ticket 02). Loading and error rendering (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
