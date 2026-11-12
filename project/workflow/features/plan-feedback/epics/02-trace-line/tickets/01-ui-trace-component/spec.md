# Ticket 01 · Trace component

Feature: `plan-feedback` · Epic: `02-trace-line` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/plan-feedback/brief.md` (decisions 1, 4)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md` ("Component library", "Composition"), `packages/ui/README.md` ("Assistant parts", "Work on it": fixtures, stories, fidelity)
- `docs/design/modules/00-shell/brief.md` "States" Loading and the artboards `docs/design/mockups/shell/Assistant-Thinking.dc.html`, `Assistant-Tool.dc.html`, `Assistant-Answered.dc.html`, `Assistant-Trace.dc.html` (the `.wk`, `.th`, `.tr` styles in their `<style>`); `docs/design/mockups/analysis/Workbook-Task.dc.html` and `Plan-Trace-Open.dc.html` (the trace under a Plan card, grouped by step)
- `packages/ui/src/components/assistant-panel/working-line.tsx`, `thought.tsx` and their fixtures, stories and tests; `packages/ui/src/components/spinner/spinner.tsx`; `packages/ui/src/components/plan/plan.tsx` (how a design-system comment and `useRender` parts are written)
- `packages/ui/src/components/primitives/accordion.tsx` (reduced-motion handling)

## Requirement

`@helios/ui` exports one `Trace` part that draws the collapsible trace line in its three states and retires `WorkingLine` and `Thought` (`TurnStatus` stays where it is).

- `Trace` (root, `role="group"`): a head `<button aria-expanded>` with a chevron (right when closed, down when open) and a label; a body shown only when open.
- Working state (`working` true): the head shows the 12 px spinner (`Spinner`, 1.5 px border) after the chevron and the `live` text in italics, one line cut with an ellipsis (the newest line of the trace); the label is a polite live region. Opened while working, the body shows the lines so far and the last line carries the spinner.
- Done state: no spinner; the head reads the `label` the app passes ("Thought for 4 s", "Worked for 2 min 40 s · 5 steps"). Open or closed as the app says.
- Body: optional thinking paragraphs (blank lines separate them), then `groups`: each with an optional `title` ("Step 2 · Match each result to the discharge time") and `lines` (`text`, optional `durationMs` shown as "1.1 s", optional `failed` in the danger tone, optional `link` rendered through a `render` slot so the app can pass a router link labelled "Open", optional `running` with the spinner). A group without a title draws no header. 12 px, muted, left hairline, as `Thought` draws today.
- Helpers exported from the same file: `formatWorked(ms, steps)` → "Worked for 4 s · 2 steps" / "Worked for 2 min 40 s · 5 steps" (minutes and seconds from 60 s), `formatThought(ms)` → "Thought for 4 s" (at least 1 s).
- Reduced motion: the spinner stops (the bundle's rule) and the chevron does not animate.
- `WorkingLine` and `Thought` and their fixtures, stories and tests are removed; the README's "Assistant parts" lists `Trace` with one sentence; the fixture rebuilds the design-system preview of the working line and the folded thought with the new part so `fidelity -- --all` still passes for `assistant-panel`.
- Stories: working closed, working open, done closed, done open with groups and a link, a failed line; tests: aria-expanded toggles, live text present, label formats, group headers, link slot.

## Acceptance

1. Given the stories, when `pnpm --filter @helios/ui test` runs, then the `Trace` tests pass and no test imports `WorkingLine` or `Thought`.
2. Given `formatWorked(160000, 5)`, then "Worked for 2 min 40 s · 5 steps"; given `formatWorked(4000, 2)`, "Worked for 4 s · 2 steps"; given `formatThought(300)`, "Thought for 1 s".
3. Given the fidelity script for the assistant-panel fixture, then it passes.

## Constraints

- Tokens only, no hex; the component draws, it never fetches or decides what the line says.
- Design-system comment at the top of the file naming the classes it mirrors (`.wk`, `.th`, `.tr`).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change in `apps/web` (ticket 02).
- The Plan step glyph (`03-one-plan-card/01`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `test` and `build` are green; `pnpm --filter @helios/ui fidelity -- --all` passes except the two known pre-existing failures (`home/Home-Dark`, `transforms/Main`).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
