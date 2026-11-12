# Ticket 06 · Unavailable

Feature: `assistant-connection` · Epic: `02-web-connection` · Size: M · Depends on: `02-web-connection/04-thought-stopped-failed`

## Read first

- `docs/design/modules/00-shell/brief.md` (States: Error, Assistant unavailable; Decision log 2026-10-20)
- `docs/design/05-pending.md` row 71 (closed: the copy)
- Artboard `docs/design/mockups/shell/Assistant-Unavailable.dc.html` (the `.cn-bar` and `.as-off` rules in `build_shell.py`)
- `docs/decisions/0015-assistant-contract.md`
- `AGENTS.md` (rules 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/alert/alert.tsx`, `packages/ui/src/components/assistant-panel/assistant-panel.tsx` (`AssistantUnavailable`), `packages/ui/src/components/spinner/spinner.tsx`
- `apps/web/src/shell/AppTopbar.tsx`, the Shell layout that places the topbar, `AssistantConversation.tsx`, `apps/web/src/stores/assistant.ts` (`connection`, `not_sent`), `apps/web/src/services/assistant/` (`health`)

## Requirement

When the service cannot be reached the person is told, nothing is lost, and the app notices by itself when it is back.

**Library.**
- `NoticeBar` with props `tone` (`"warn"` only for now), `busy` (boolean) and children: a 34 px bar, full width, warn-soft background with a 1 px warn bottom border, 12 px text, 24 px side padding, a 12 px spinner at the left when `busy`, `role="status"`. Exported; story "Notice bar · reconnecting".
- `AssistantUnavailable` (exists) accepts a `title` and children for the one-line explanation, if it does not already; style as the artboard: 14 px semibold title, 13 px muted line.

**Dock and Shell.**
- While the store's `connection` is `"unavailable"`: the Shell renders `NoticeBar` directly under the topbar, above the page content, with `busy` and the text `Reconnecting to the Assistant…`; the dock's body shows, below the turns, `AssistantUnavailable` with the title `The Assistant is not connected` and the line `Your question is kept in this conversation and can be sent again when the Assistant is back. ⌘K still searches.` (on Windows and Linux `Ctrl+K` replaces `⌘K`, as the Shell already does for shortcuts); the Ask field, Ctrl+K and the composer keep working.
- A turn whose `failure.code` is `not_sent` shows `TurnStatus not-sent` with the message `the Assistant is not connected` and Retry; its question stays in the conversation.
- While `connection` is `"unavailable"` the store calls `health()` every 15 seconds; a successful answer sets `"connected"`, which removes the bar and the panel explanation. The probe stops when connected. The probe starts on app load too when the first `listConversations` fails.
- Any assistant call that succeeds while unavailable also sets `"connected"`.

## Acceptance

1. Library tests: `NoticeBar` renders its text with `role="status"` and the spinner when busy.
2. Dock and Shell tests with a mocked store: `connection` `"unavailable"` renders the bar with the exact text and the panel explanation with the exact title and line; `"connected"` renders neither; a `not_sent` turn renders `Not sent · the Assistant is not connected` with Retry calling `retry`.
3. Store tests with fake timers: after a `network` failure the store probes `health` every 15 s and flips to `"connected"` on the first success, then stops probing.
4. `pnpm --filter @helios/ui check`, `test`; `pnpm --filter @titration/web check`, `test` green; Storybook builds.

## Constraints

- Implement the artboard (rule 10); the bar is the Shell's, not the dock's; no modal, no toast (UX rules).
- Copy exactly as above (row 71); vocabulary rule 9.
- No logging in the browser.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reconnecting for other services; retrying sends automatically; the catalog's unavailable state (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `test`, `pnpm --filter @titration/web check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
