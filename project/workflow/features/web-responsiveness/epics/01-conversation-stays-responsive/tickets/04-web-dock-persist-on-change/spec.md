# Ticket 04 · The panel state is stored only when it changes

Feature: `web-responsiveness` · Epic: `01-conversation-stays-responsive` · Size: S · Depends on: `01-conversation-stays-responsive/02-web-stream-batching`, `01-conversation-stays-responsive/03-web-turn-isolation`

## Read first

- `AGENTS.md` (rules 2, 3, 9, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0013-web-app-architecture.md`, line 16 (stores persist under `titration.<domain>` with `partialize`)
- `docs/modules/00-shell/assistant-connection/brief.md`, line 57
- `apps/web/src/stores/assistant.ts` (`persist` 247-767, `dockKey` 235, `partialize` 765)
- GitHub issue #124

## Requirement

The `assistant` store persists the panel state (`openTabs`, `activeId`, `open`, `width`) to the browser store. The persist middleware serialises and writes it after every store update, so it writes on every stream update although the persisted part did not change. When the ticket is done, the browser store is written only when the persisted part changed. What is persisted, its key and its shape stay the same, so a panel state stored before this change is still read.

## Acceptance

Each statement is covered by a test in `apps/web/src/stores/assistant.persist.test.ts` whose title is the quoted text.

1. "a streamed turn writes nothing to the browser store": a whole fake stream of 200 deltas makes zero `setItem` calls.
2. "opening, closing, resizing and switching tabs each write once".
3. "a stored panel state from before is restored": a value stored in today's shape under today's key rehydrates `openTabs`, `activeId`, `open` and `width`.

## Constraints

- Key (`dockKey()`), shape and organization scoping of the persisted value do not change.
- No new dependency.

## Out of scope

- Persisting Conversations or turns locally (they live on the server, ADR 0018).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
