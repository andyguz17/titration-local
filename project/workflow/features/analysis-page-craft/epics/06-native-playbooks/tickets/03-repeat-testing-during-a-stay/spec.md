# Ticket 03 · The page of "Repeat testing during a stay" drawn freely

Feature: `analysis-page-craft` · Epic: `06-native-playbooks` · Size: L · Depends on: `05-free-pages/01-frame-allows-page-styles`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/playbook-authoring/SKILL.md`, `services/titration/playbooks/README.md`
- `services/titration/playbooks/repeat-testing-during-a-stay/` (every file: `guide.md`, `working-notes.md`, `playbook.json`, `analyses/repeat-testing-during-a-stay/page.jsx`, `calculations.json`, the calculations)
- `services/titration/playbooks/tests-pending-at-discharge/analyses/tests-pending-at-discharge/page.jsx` and its `working-notes.md`: the level to reach and how it stays in harmony with Titration (theme tokens, no hex)
- `docs/decisions/0042-page-check-on-the-server-and-pages-drawn-freely.md` point 6

## Requirement

Rewrite `analyses/repeat-testing-during-a-stay/page.jsx` of the native playbook `repeat-testing-during-a-stay` as a composed page at the level of the TPAD page: its own drawing for everything that shows data (no `Chart`, `LineChart` or `BarList`), an order that reads as one argument from the Guide's questions, hover on its drawings, an entry animation that reduced motion stops, theme tokens only. This is your best creative work for this topic, not a copy of TPAD's layout: each playbook has its own composition.

The calculations and what they return stay as they are unless the page needs a column, in which case the calculation changes with it. Bump `version` in `playbook.json` and record in `working-notes.md` what is the page's own drawing and why.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `services/titration/playbooks/repeat-testing-during-a-stay/analyses/repeat-testing-during-a-stay/page.jsx` imports no `Chart`, `LineChart` or `BarList` and contains at least one `<svg` of its own.
2. It contains no hex colour and no `rgb(`/`hsl(` colour except neutral shadows; colours are `var(--…)` tokens.
3. It defines an animation and stops it under reduced motion.
4. The write door accepts it (the titration tests that read every playbook pass) and the frame test renders it with no error-kind problem.
5. `version` in `playbook.json` is higher than on `origin/main`; `working-notes.md` has the dated decision.
6. Every number the previous page showed is still shown, from the same calculation.

## Constraints

- The forbidden syntax of ADR 0035 point 5 (no loops, `async`, timers).
- Every piece of the page's own markup that the person may point at is wrapped in `Part` with an `id`.
- The Guide's definitions and the calculations' meaning do not change.
- English copy; vocabulary of AGENTS.md rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The other playbooks.
- New calculations for new questions.
- Removing the chart parts from the kit.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
