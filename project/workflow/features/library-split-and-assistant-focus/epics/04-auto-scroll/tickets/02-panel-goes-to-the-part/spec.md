# Ticket 02 · The analysis panel goes to the part the Assistant changed

Feature: `library-split-and-assistant-focus` · Epic: `04-auto-scroll` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/ui/SKILL.md`
- `AGENTS.md` rules 2, 9, 10, 13, 20
- `apps/web/src/artifact-frame/frame/part-reveal.ts`, `new-marks.ts`
- `apps/web/src/stores/page-frame.ts` (`revealWhenDrawn`, `revealIfWaiting`, `stopRevealing`)
- `apps/web/src/pages/conversation/AnalysisPageFrame.tsx` (l.229)
- `apps/web/src/artifact-frame/useArtifactFrameHost.ts` (reveal-new, stop-reveal 511, new-marks 625, offer-place/show-offer 685)
- `apps/web/src/artifact-frame/frame/main.tsx` (`showOffer` 301, `previewReveal` 176)
- `apps/web/src/stores/assistant.ts` (l.929 add from preview, l.953 takePartOut)
- `apps/web/src/pages/conversation/AnalysisVersionLine.tsx` (l.59)

## Requirement

Every action of the Assistant on the open analysis leaves the affected part in view, reusing the existing reveal: (a) a new version written by the Assistant (`titration_edit_page`, `titration_write_page`, calculations) reveals its first part marked new, as adding from a preview already does; (b) when one turn touches several parts, the first one; (c) a part taken out leaves the panel where it was (no jump); (d) the options block (`show-offer`) and the full-size preview stop on a hand scroll and are instant under reduced motion, like `part-reveal`; (e) a hand scroll in the panel stops every reveal until the next change.

## Acceptance

1. Asking for a change to a lower part moves the panel to that part when the new version is drawn.
2. Removing a part does not move the panel.
3. Scrolling the panel by hand during the change is not overridden.
4. Under reduced motion the moves are instant.

## Constraints

- No timers or thresholds.
- Do not style or test the look of the analysis content (analysis-content-is-the-assistants).
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Assistant pointing to a part (03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code. No test of colours, borders or CSS classes.
- Nothing committed; the report lists the files touched.
