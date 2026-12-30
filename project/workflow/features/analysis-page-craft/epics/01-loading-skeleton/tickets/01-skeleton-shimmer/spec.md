# Ticket 01 · The loading skeleton moves as the artboard draws it

Feature: `analysis-page-craft` · Epic: `01-loading-skeleton` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/ui/SKILL.md`
- `docs/design/mockups/conversation-first/project/Artifact-Making.dc.html` and `conversation-first.css` (`.cv-skel`, `@keyframes cv-shimmer`, lines 130-137): the drawn skeleton
- `packages/ui/src/components/primitives/skeleton.tsx` and `primitives.test.tsx` (the test that requires no animation)
- `packages/ui/src/page/part-data.tsx` (`data-slot="page-loading"`), `chart.tsx`, `data-table.tsx`, `stat.tsx`, `controls.tsx`: the kit's loading bars

## Requirement

The shared `Skeleton` of `@helios/ui` and the loading bars of the page kit move with the shimmer the artboard `Artifact-Making` draws, and stand still when the person prefers reduced motion. The comment and the test that say loading has no motion are replaced: the design draws it moving.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A `Skeleton` rendered with default settings has a running CSS animation (its computed `animation-name` is not `none`).
2. With `prefers-reduced-motion: reduce` the same element has no running animation and keeps its grey bar.
3. Every `data-slot="page-loading"` bar of the page kit (Stat, DataTable, Sentence, Select, the default bar) animates the same way and stops the same way.
4. The shimmer uses theme tokens only (no hex), in light and dark.

## Constraints

- The frame's policy is `style-src 'self'`: the keyframes live in the app's stylesheet, never in a `<style>` written at run time.
- No new dependency.
- `Table`'s skeleton rows and any other user of `Skeleton` get the same motion; do not fork a second skeleton.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A page-level skeleton drawn by the panel while the Assistant writes (not built today; pending row 285 if raised).
- Changing sizes or layout of the loading bars.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
