# Ticket 03 · Slash menu

Feature: `assistant-connection` · Epic: `04-commands` · Size: M · Depends on: `04-commands/02-run-a-command`, `03-history-from-the-service/01-conversations-from-the-service`

## Read first

- `docs/design/modules/00-shell/brief.md` (Walkthrough point 8; Admin sets it per role)
- Artboard `docs/design/mockups/shell/Assistant-Slash.dc.html` (the menu above the composer: groups, rows with command and description, the foot "↑↓ choose · Tab insert · Set per role in Admin") and `docs/design/05-pending.md` rows 76 and 78
- `docs/decisions/0015-assistant-contract.md` (`GET /catalog`, `command` in the turn body)
- `AGENTS.md` (rules 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/slash-menu/slash-menu.tsx` (`SlashMenu`, `SlashMenuGroup`, `SlashMenuItem`), `packages/ui/src/components/composer/composer.tsx`
- `apps/web/src/shell/AssistantComposer.tsx`, `apps/web/src/stores/assistant.ts`, `apps/web/src/services/assistant/`, `apps/web/src/shell/` (the router: how the current page path is known)

## Requirement

Typing `/` shows what the Assistant can do here.

- Service function `getCatalog(pageKind)`; the store keeps `catalog` per page kind with `loadCatalog(pageKind)` (called when the dock opens and when the page kind changes; cached per page kind for the session; reloaded when `connection` goes from unavailable to connected). Page kind from the current route: the first path segment of the Shell's sidebar entries (`/` → `home`, `/analyses` → `analyses`, `/reports` → `reports`, `/cds` → `cds`, `/tasks` → `tasks`, `/sources` → `sources`, `/transforms` → `transforms`, `/monitoring` → `monitoring`, `/explore` → `explore`, `/admin` → `admin`, else `other`, which asks the service with `page=home`'s rules for commands valid everywhere: send `page=other` is invalid, so the store sends no request and shows only commands cached for... no: `other` sends `page=home`; every current page maps to one of the ten kinds, so `other` is a safeguard only).
- The composer opens `SlashMenu` above itself when the text starts with `/` and the caret is within the first word; the menu lists the catalog's commands grouped in order Answers here, Proposes in the page, Does now (groups with no command are omitted), each row `/<name>` and its description; typing filters by name prefix (case-insensitive); ↑↓ move the selection, Enter or Tab inserts `/<name> ` and closes the menu, Escape closes it; the foot reads `↑↓ choose · Tab insert · Set per role in Admin`. Clicking a row inserts it too.
- Sending a text that starts with `/<name>` where `<name>` is in the catalog sends the turn with `command: {name}` and the text as typed; a `/` word not in the catalog sends a plain question (no `command`).
- Empty state (row 76): when the catalog for the page has no commands, the menu shows one line `No commands here`. Unavailable state (row 76): when the catalog could not be loaded (`connection` unavailable or the request failed), the menu shows `Commands are unavailable; plain questions still work`; sending still works as a plain question.
- Vocabulary and copy exactly as above. The menu is not a modal: it sits in the composer's foot as the artboard draws.

## Acceptance

1. Store tests: `loadCatalog("home")` stores the result and does not refetch on a second call; a failed load marks the catalog unavailable for that page; the route-to-page-kind mapping for the ten entries and `/`.
2. Composer tests with a mocked store: typing `/` shows the three groups in order with their commands and descriptions; typing `/ex` leaves `/explain`; Enter inserts `/explain ` and closes; Escape closes; an empty catalog shows `No commands here`; an unavailable catalog shows the unavailable line; submitting `/explain what is this` calls `ask` with `command {name: "explain"}`; submitting `/zzz hi` calls `ask` without `command`.
3. `pnpm --filter @titration/web check` and `test` green; `boundary.test.ts` passes.

## Constraints

- Use the library's `SlashMenu*` parts; fix gaps in `packages/ui` (rule 10, ui skill).
- Vocabulary (rule 9); no logging.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Starters, the proposal box and the command line in the turn (ticket 04); `@` context tokens.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
