# Ticket 02 · The page goes to the added parts

Feature: `preview-eye-travel` · Epic: `03-adding-the-chosen` · Size: M · Depends on: `03-adding-the-chosen/01-sign-of-work`

## Read first

- `AGENTS.md` (rules 9, 10, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, points 15, 16 and 19 and Decision log v20
- `docs/modules/02-analysis/assistant-options-carousel/brief.md`, "Adding the chosen, in motion"
- `/home/andres/Helios/titration/.claude/workflow/features/options-add-feedback/handoff.md`, "Findings from the code": read, not reproduced; confirm the cause before fixing
- `gh issue view 778`
- `docs/design/mockups/conversation-first/project/Options-Adding.dc.html`
- `apps/web/src/pages/conversation/ShownPageFrame.tsx`, `useRevealWhenWritten`, `shownPage.ts`, `apps/web/src/stores/page-frame.ts`, `apps/web/src/stores/assistant.ts`
- `apps/web/frame-test/part-in-view.spec.ts`

## Requirement

At the click the page of the analysis goes to the place where the options are offered. When the version is drawn, the first added part is in view and stays in view while the parts take their height. A person who scrolls after the click is left where they are. If an earlier version or the Source view is open, the newest version opens in the Visual view first.

## Acceptance

1. Given a long page scrolled to its top, when the chosen are added and nothing is touched, then at the end the first added part is in view with its tag, also after every calculation has answered.
2. The same when the person had scrolled the page while choosing: only a scroll made after the click counts.
3. Given a scroll by hand after the click, then the page stays where the person left it, and the marks and the count are there.
4. Given an earlier version or Source open, when the chosen are added, then the newest version opens in Visual and point 1 holds.
5. It happens too when the add continues a version made in the same turn, so that its number does not rise.
6. With reduced motion the page goes there at once.
7. Cancel does not move the page. A preview added from an answer behaves as before.
8. The version goes up by one at most, and "N new in this version" counts parts that follow one another as one.

## Constraints

- One way to ask the page for a reveal, shared with the preview; do not add a second.
- Colours only through the tokens of the design system (`--series-2`, `--series-5`, `--series-4`), never hex values; both themes.
- With `prefers-reduced-motion: reduce` the colours are still and nothing travels, opens or folds.
- No test of looks: no assertion on colours, borders, shadows, timings or CSS classes. Tests are deterministic, with no wall-clock bound.
- No new dependency. Follow the structure of the workspace; anything new is stated in the report.

## Out of scope

- The travel and the frame: next ticket.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that states the old behaviour is changed, not deleted without a replacement.
- `check` and `test` of every workspace touched are green (`pnpm --filter @titration/web …`, `pnpm --filter @helios/ui …`).
- READMEs that describe the changed behaviour are true again (AGENTS.md rule 13).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
