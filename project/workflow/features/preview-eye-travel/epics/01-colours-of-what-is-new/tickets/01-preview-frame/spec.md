# Ticket 01 · The frame of a preview at full size

Feature: `preview-eye-travel` · Epic: `01-colours-of-what-is-new` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 9, 10, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, points 15, 16 and 19 and Decision log v20
- `docs/modules/02-analysis/analysis-preview-full-size/brief.md`, "On the page"
- `docs/design/mockups/conversation-first/gen/after_demo/after_demo.css`, the rules `--px-*` and `.px-proposed*`: the approved look
- `docs/design/mockups/conversation-first/project/Preview-Full.dc.html` and `Options-Full.dc.html`
- `packages/ui/src/components/preview-box/proposed-part.tsx`, `packages/ui/src/styles/styles.css` (about lines 799 to 882)

## Requirement

The dashed frame round a part at full size has three colours that turn round it once every 14 s, the dashes staying still. The eye icon and the words of its label carry the same hues, moving with it, dark enough on a light page and light enough on a dark one to be read. The frame is a little wider than the text column and leaves about 30 px between its border and the figure. The same frame serves an option of the Assistant.

## Acceptance

1. Given a preview at full size, when the person looks at it, then the border is dashed in violet, pink and orange, and two pictures taken some seconds apart show the colours in different places and the dashes in the same place.
2. The label reads "Preview · not in the analysis yet", or "Option · not in the analysis yet" for an option, and its words contrast with the page at 4.5 to 1 or more at any moment, in both themes.
3. The figure, the sentence and the buttons of the foot are as before; nothing in the page is covered or cut at any width the page supports.
4. With reduced motion the colours are there and still.
5. The words of the label are read by a screen reader as before.

## Constraints

- The frame lives in the page of the analysis, inside its sandboxed frame: check that what is used (masks, animated custom properties) works there, and that a browser without it still shows a dashed border and readable words.
- Colours only through the tokens of the design system (`--series-2`, `--series-5`, `--series-4`), never hex values; both themes.
- With `prefers-reduced-motion: reduce` the colours are still and nothing travels, opens or folds.
- No test of looks: no assertion on colours, borders, shadows, timings or CSS classes. Tests are deterministic, with no wall-clock bound.
- No new dependency. Follow the structure of the workspace; anything new is stated in the report.

## Out of scope

- The travel, the fold and the rule of what is new: other tickets.
- The eye of an option: it draws the option at once, as today.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that states the old behaviour is changed, not deleted without a replacement.
- `check` and `test` of every workspace touched are green (`pnpm --filter @titration/web …`, `pnpm --filter @helios/ui …`).
- READMEs that describe the changed behaviour are true again (AGENTS.md rule 13).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
