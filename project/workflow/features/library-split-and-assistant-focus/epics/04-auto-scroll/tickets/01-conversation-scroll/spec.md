# Ticket 01 · Question-to-top as the only conversation scroll

Feature: `library-split-and-assistant-focus` · Epic: `04-auto-scroll` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/ui/SKILL.md`
- `AGENTS.md` rules 2, 9, 10, 13, 20
- `apps/web/src/flag-names.ts`, `apps/web/src/flags.ts`, `apps/web/vite.config.ts` (l.94-96)
- `apps/web/src/shell/AssistantConversation.tsx` (l.263)
- `apps/web/src/shell/QuestionScroll.tsx`, `apps/web/src/shell/useFollowEnd.ts`
- `apps/web/src/shell/AssistantFollow.test.tsx`, `FrameScroll.test.tsx`, `shellClientTools.test.tsx`, `currentPage.test.tsx`, `flags.test.ts`
- `apps/web/README.md` (Flags table)
- `docs/modules/01-conversation/conversation-look/brief.md` (l.86, 97)

## Requirement

`QuestionScroll` becomes the only behaviour: remove the flag `question_scroll` (WEB_FLAGS, README Flags table, any env), `FollowEnd`/`useFollowEnd` and their tests. Fix what is missing, after trying it by hand: (a) opening an existing conversation shows its end (unchanged); (b) a new question goes to the top, the answer grows below; when the answer ends, or suggestions, previews or options arrive, the column does not move; (c) a hand scroll (wheel, touch, keys, scrollbar) during a turn stops any automatic move until the next question; (d) reduced motion makes every move instant; (e) beside an analysis and at full width alike. The flag `page_titles` stays.

## Acceptance

1. A long answer is readable from its first line without scrolling, beside an analysis and at full width.
2. Reopening a conversation shows its end.
3. Scrolling by hand during an answer is never overridden.
4. `question_scroll` and `useFollowEnd` no longer exist in `apps/web`.

## Constraints

- No timers or thresholds to hide motion (no-loader-timers).
- Tests do not use wall-clock bounds.
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The analysis panel (02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code. No test of colours, borders or CSS classes.
- Nothing committed; the report lists the files touched.
