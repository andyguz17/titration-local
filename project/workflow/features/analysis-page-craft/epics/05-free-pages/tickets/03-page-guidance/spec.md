# Ticket 03 · The Assistant's guidance for a page: free drawing, its best creative work, references first

Feature: `analysis-page-craft` · Epic: `05-free-pages` · Size: M · Depends on: `05-free-pages/01-frame-allows-page-styles`, `05-free-pages/02-read-reference-pages`, `04-assistant-sight/03-fix-only-broken-guidance`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md` (whole), `.agent/agents/assistant.md`, `.agent/skills/product/titration-overview/SKILL.md`
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (fixed skill ids, required phrases, the kit table bound to `packages/ui/schemas/page-scope.v1.json`, the 150-line limit), `skill-library.ts`
- `services/titration/playbooks/tests-pending-at-discharge/analyses/tests-pending-at-discharge/page.jsx` (what free drawing with theme tokens looks like) and its `working-notes.md`
- `docs/decisions/0042-page-check-on-the-server-and-pages-drawn-freely.md` points 6 and 7

## Requirement

A new skill `page-craft` (kind `product`), loaded with `analysis-page` before the first write of a page, and the matching edits of `analysis-page`. Its content:

- The standing brief: every page is the Assistant's best creative work, composed for the question, in harmony with Titration, without the person asking for it. It decides the size of the page for the question.
- What a page can do (functional, no recipe of looks): its own SVG and markup, its own `<style>` with `@keyframes`, hover, state, entry animation; animation written so reduced motion stops it; widths that follow the panel; the theme's tokens by name (`--foreground`, `--foreground-strong`, `--muted-foreground`, `--muted`, `--border`, `--background`, `--chart-1` to `--chart-6`) so the page follows light and dark; colours of its own only when the person gives them.
- What breaks a page and how the check names it.
- Where looks come from, in order: what the person gave in this Conversation (a palette, parts, an attached image); then the Organization's own analyses and playbooks; then the native playbooks. `titration_list_reference_pages` lists them and the reads return their source. With none of the first two it leans on its own imagination and the native ones.
- The kit as a reference of the product's common parts, form controls above all: use one, write a similar one or write another, as the page needs. No sentence that prefers the kit.

In `analysis-page` the sentence "Prefer these parts so the page looks like the product" goes, and the paragraph on writing a long page in parts stays.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The skill `page-craft` exists, is listed among the skills offered and is named by `analysis-page` as loaded before the first write of a page.
2. No skill file contains "Prefer these parts".
3. `page-craft` names the three sources of looks in that order and the two reads.
4. `page-craft` names the theme tokens and reduced motion.
5. Every knowledge-file test passes, including the forbidden words and the line limits.
6. Asked `How many laboratory reports are there by status, and how did that change by month?` with no playbook installed, the page that results contains markup of its own (an `svg` or styled elements not from the kit).

## Constraints

- Guidance and references, never a script or a fixed look: no colour values, no layout recipe, no named chart types to use.
- The kit table of `analysis-page` still equals `page-scope.v1.json` as it is when this ticket lands (the chart parts leave in `06-native-playbooks/06-kit-without-charts`).
- The system prompt stays identical on every turn; the skill is loaded on demand.
- English; vocabulary of AGENTS.md rule 9; no name of a dataset or a drawing library.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Removing the chart parts from the kit.
- Scripting when the Assistant asks the person about looks.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
