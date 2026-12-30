# Ticket 03 · The Assistant can bring a part into view

Feature: `library-split-and-assistant-focus` · Epic: `04-auto-scroll` · Size: M · Depends on: `04-auto-scroll/02-panel-goes-to-the-part`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/ui/SKILL.md`
- `AGENTS.md` rules 2, 9, 10, 13, 20
- `.agents/skills/backend/SKILL.md`
- `services/assistant` client tools (how existing client tools are declared and run in the web; e.g. those in `apps/web/src/shell/shellClientTools.ts`)
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md`
- `apps/web/src/artifact-frame/useArtifactFrameHost.ts` (`show-figure` used by `useTaskFigure`)

## Requirement

A client tool (e.g. `show_part`) lets the Assistant bring one part of the open analysis into view, by the part's id as the page's parts carry it; the web runs it through the frame (reuse `show-figure`/`part-reveal`) and answers ok or not found. Its description says when to use it (answering about, or pointing to, a part of the open analysis), without per-phrase rules. The analysis-page skill mentions it in one line. A hand scroll stops it like any reveal.

## Acceptance

1. Asked about a figure lower on the page, the Assistant calls the tool and the panel shows that figure.
2. An unknown part id answers not found and nothing moves.

## Constraints

- Tests check the tool call and the frame message, never the prose (rule 21).
- Assistant judgement, not scripted (assistant-judgement-not-scripted).
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New page parts or new analysis features.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code. No test of colours, borders or CSS classes.
- Nothing committed; the report lists the files touched.
- `services/assistant` check and test commands green.
