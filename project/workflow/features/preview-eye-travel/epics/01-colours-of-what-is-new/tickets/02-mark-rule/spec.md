# Ticket 02 · The rule of "New in version N"

Feature: `preview-eye-travel` · Epic: `01-colours-of-what-is-new` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 9, 10, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, points 15, 16 and 19 and Decision log v20
- `docs/modules/02-analysis/analysis-new-mark/brief.md`
- `docs/design/mockups/conversation-first/gen/after_demo/after_demo.css`, `.px-new-a`; `docs/design/mockups/conversation-first/project/Proposed-Kept-A.dc.html`
- `packages/ui/src/page/new-mark.tsx`, `packages/ui/src/styles/styles.css`

## Requirement

The rule on the left of what the latest version added or changed is 2.5 px wide, in the same three colours, which run down it very slowly (14 s). The part starts 18 px from it. The tag "New in version N" has a soft tint of the same colours (each at 20% over the sheet) that moves as slowly, with its text in the strong text colour; its words, place and size do not change, nor does the count. The colours of the rule are defined once and shared with the frame of a preview.

## Acceptance

1. Given a version that added a part, then the rule has the three colours for the full height of the part, and two pictures some seconds apart differ in it.
2. Given a part the Assistant changed, then it carries the same rule.
3. The tag "New in version N" is a soft tint of the three colours, its text readable (4.5 to 1 or more) in both themes, and "1 new in this version" goes to the part as before.
4. Several blocks that are one new part have one rule, unbroken.
5. With reduced motion the rule and the tag are still. In an exported PDF the analysis is as today.

## Constraints

- The rule stays when the page is drawn again; it plays no arrival of its own.
- Colours only through the tokens of the design system (`--series-2`, `--series-5`, `--series-4`), never hex values; both themes.
- With `prefers-reduced-motion: reduce` the colours are still and nothing travels, opens or folds.
- No test of looks: no assertion on colours, borders, shadows, timings or CSS classes. Tests are deterministic, with no wall-clock bound.
- No new dependency. Follow the structure of the workspace; anything new is stated in the report.

## Out of scope

- The fold that ends in this rule: `02-the-movement/03-border-folds`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that states the old behaviour is changed, not deleted without a replacement.
- `check` and `test` of every workspace touched are green (`pnpm --filter @titration/web …`, `pnpm --filter @helios/ui …`).
- READMEs that describe the changed behaviour are true again (AGENTS.md rule 13).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
