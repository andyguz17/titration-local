# Ticket 03 · Working line and Stop

Feature: `assistant-connection` · Epic: `02-web-connection` · Size: M · Depends on: `02-web-connection/02-assistant-service-and-store`

## Read first

- `docs/design/modules/00-shell/brief.md` (States: Loading; Decision log 2026-10-20)
- Artboards `docs/design/mockups/shell/Assistant-Connecting.dc.html`, `Assistant-Thinking.dc.html`, `Assistant-Tool.dc.html` (the `.wk`, `.wk__live` and `.as-stop` rules in `build_shell.py` give sizes and colours)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-connection/brief.md` (decisions 4 and 5)
- `AGENTS.md` (rules 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0012-helios-ui-component-library.md`
- `packages/ui/src/components/composer/composer.tsx`, `packages/ui/src/components/spinner/spinner.tsx` (`Spinner`, `BusyStatus`), `packages/ui/src/components/assistant-panel/assistant-turn.tsx`, `packages/ui/src/index.ts`, the Storybook stories beside them
- `apps/web/src/shell/AssistantConversation.tsx`, `AssistantComposer.tsx`, `apps/web/src/stores/assistant.ts`

## Requirement

While the Assistant works the person sees what it is doing, and can stop it.

**Library (`packages/ui`).**
- `WorkingLine` with props `label` (string) and `thought` (string, optional): a `role="status"` block; the line is 12 px, muted colour, a 12 px spinner (1.5 px border) and the label; when `thought` is given, a second line under it, 12 px italic muted, single line, ellipsis, indented 20 px, max width 380 px. Tokens only, as the artboards.
- `ComposerStop`: a 28 px square button with a 1 px outline border, 8 px radius, surface background, holding a 9 px filled square, `aria-label="Stop"`, `title="Stop"`; sits where `ComposerSubmit` sits. `Composer` accepts either in its tools slot (no new prop if the slot already takes children; otherwise a `trailing` prop).
- Both exported from the index; one story each ("Assistant working line" with the three labels and the thought variant; "Composer · stop").

**Dock (`apps/web`).** For the active conversation's `pending` turn:
- The working line shows under the question, in the place the answer will take: label `"Connecting…"` until the first event after `turn`; `"Thinking…"` once a `thinking` delta arrived or when `turn` arrived and nothing else yet after 300 ms; `"Consulting <label>…"` while a step is `running` (the step's `label`); back to `"Thinking…"` when the step finishes and no text arrived yet. The `thought` prop is the last sentence of the turn's `thinking` so far (split on `.`, `!`, `?` followed by a space or end, and on newlines; the last non-empty fragment, trimmed), absent while `thinking` is empty.
- The line disappears when the first `text` delta arrives (the answer renders as it grows, through the existing rich text) and when the turn ends in any status.
- The composer shows `ComposerStop` instead of Send while the active conversation has a pending turn; typing stays possible; Enter does nothing while pending. Clicking Stop calls the store's `stop`; the answer stops growing and Send returns when `done` arrives.

## Acceptance

1. Library tests: `WorkingLine` renders the label and, when given, the thought with the single-line style; `ComposerStop` is a button labelled Stop.
2. Dock tests with a mocked store: a pending turn with no events shows "Connecting…"; with `thinking` `"First idea. Second idea"` shows "Thinking…" and the thought "Second idea"; with a running step labelled "the de-identified sample" shows "Consulting the de-identified sample…"; with a non-empty answer shows no working line; the composer shows Stop while pending and Send otherwise; clicking Stop calls `stop` with the conversation id.
3. Storybook builds with the two new stories (`pnpm --filter @helios/ui build-storybook` or the repository's equivalent check).
4. `pnpm --filter @helios/ui check`, `test`; `pnpm --filter @titration/web check`, `test` green; the ui skill's grep for hex colours and raw `<button` in `apps/web/src` finds nothing new.

## Constraints

- Implement the artboards; no state that is not drawn (rule 10); gaps fixed in `packages/ui`, not in the app.
- Vocabulary: Assistant, Conversation; the labels exactly as above (rule 9).
- No logging in the browser.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- "Thought for N s", Stopped, Failed (ticket 04); sources (ticket 05); Unavailable (ticket 06).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `test`, `pnpm --filter @titration/web check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
