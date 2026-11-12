# Ticket 04 · Thought, Stopped and Failed

Feature: `assistant-connection` · Epic: `02-web-connection` · Size: M · Depends on: `02-web-connection/03-working-line-and-stop`

## Read first

- `docs/design/modules/00-shell/brief.md` (States: Loading, Error; Decision log 2026-10-20)
- Artboards `docs/design/mockups/shell/Assistant-Answered.dc.html` (folded and opened thought) and `Assistant-Stopped-Failed.dc.html` (the `.th*` and `.ts*` rules in `build_shell.py`)
- `docs/decisions/0015-assistant-contract.md` (Turn: `thinking`, `steps`, `thinkingMs`, `status`, `failure`; stream error codes)
- `AGENTS.md` (rules 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/assistant-panel/assistant-turn.tsx`, `packages/ui/src/index.ts`
- `apps/web/src/shell/AssistantConversation.tsx`, `AssistantAnswerView.tsx`, `apps/web/src/stores/assistant.ts`

## Requirement

An answered turn keeps how it was reached; a stopped or failed turn says so in one line.

**Library.**
- `Thought` with props `seconds` (number), `open` (boolean), `onToggle`, `thinking` (string), `steps` (`{label, durationMs, outcome}[]`): a button `aria-expanded` with a chevron (11 px) and the text `Thought for {seconds} s`, 11 px muted; when open, under it a block indented 15 px with a 1 px left border in the surface border colour, 12 px: the thinking text in paragraphs (split on blank lines), then a list of steps, each `label` on the left and `durationMs` formatted as `0.6 s` (one decimal) on the right, failed steps with the word `failed` after the label.
- `TurnStatus` with props `kind` (`"stopped" | "failed" | "not-sent"`), `message` (string, optional), `onRetry` (optional): one 11 px line; `stopped` renders `Stopped` in muted colour; `failed` renders `Failed · {message} · Retry` in the danger colour with Retry as a link-styled button; `not-sent` renders `Not sent · {message}` in the danger colour (used by ticket 06).
- Exported; stories "Assistant thought · folded and opened" and "Assistant turn status".

**Dock.**
- A turn with `status` `answered` or `stopped` whose `thinking` or `steps` is non-empty shows `Thought` above its answer, folded by default, `seconds = max(1, round(thinkingMs / 1000))`; the open state lives in the store per turn (not persisted). A turn with empty `thinking` and no steps shows no `Thought`.
- A `stopped` turn shows its partial answer and `TurnStatus stopped` under it.
- A `failed` turn shows `TurnStatus failed` with the message from the failure code: `rate_limited` → "the Assistant is busy, try again in a moment"; `refusal` → "the Assistant declined to answer this"; every other code (`authentication`, `model_error`, `network`, `assistant_failed`, `assistant_unavailable` and unknown) → "the Assistant could not answer right now". The code itself, the model name and token counts are never shown. Retry calls the store's `retry`.
- When the answer starts streaming (first `text`), the folded `Thought` appears immediately above the growing text with the seconds counted so far (the store keeps `thinkingMs` from the first `thinking` or `turn` event until the first `text`; the `done` value replaces it).

## Acceptance

1. Library tests: `Thought` folded shows only the button text; opened shows the paragraphs and the steps with `0.6 s`; `TurnStatus` renders the three kinds with their texts and Retry calls `onRetry`.
2. Dock tests: an answered turn with thinking shows "Thought for 4 s" for `thinkingMs` 4200 and opens on click; an answered turn without thinking or steps shows no thought; a stopped turn shows its answer and "Stopped"; a failed turn with `rate_limited` shows the busy message, with `model_error` the generic one, and Retry calls `retry` with the turn id; the string `claude` appears nowhere in the rendered panel.
3. Storybook builds with the new stories; `pnpm --filter @helios/ui check`, `test`; `pnpm --filter @titration/web check`, `test` green.

## Constraints

- Implement the artboards (rule 10); no card, no modal (UX rules); the thought opens in place.
- Vocabulary: Assistant (rule 9). Texts exactly as above.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The sources line (ticket 05); Not sent and the bar (ticket 06); proposals (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `test`, `pnpm --filter @titration/web check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
